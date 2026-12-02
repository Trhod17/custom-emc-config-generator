from types import SimpleNamespace
import pytest

from core.generators.customemc import CustomEmc
from core.generators.essentials import EssentialsItems, EssentialsWorth
from core.generators.projecte import Projecte, ProjecteOld
from core.generators.tekkitrestrict import TekkitRestrict
from core.items.item import CyclicRecipeError, ItemBase
from core.items.itemee2 import ItemEE2
from core.recipe import Recipe
from core.registry import DuplicateItemError, ItemNotFoundError, Registry


def _make_mod(name: str = "ee2") -> SimpleNamespace:
    return SimpleNamespace(name=name)


def _make_pack(
    modpack_id: str = "testpack",
    modpack_version: str = "1.0.0",
    game_version: str = "1.2.5",
    era: str = "ee2",
) -> SimpleNamespace:
    return SimpleNamespace(
        name="Test Pack",
        modpack_id=modpack_id,
        modpack_version=modpack_version,
        game_version=game_version,
        era=era,
    )


def test_item_base_emc_with_nested_recipes_and_qty() -> None:
    mod = _make_mod("minecraft")
    coal = ItemBase()
    coal.parse("coal", {"emc": 128}, mod)

    alchemical_coal = ItemEE2()
    alchemical_coal.parse(
        "alchemical_coal",
        {
            "id": 27539,
            "meta": 0,
            "qty_from_craft": 1,
            "recipe": [{"item": "coal", "qty": 4}],
        },
        mod,
    )

    nova_catalyst = ItemEE2()
    nova_catalyst.parse(
        "nova_catalyst",
        {
            "id": 175,
            "meta": 10,
            "qty_from_craft": 2,
            "recipe": [{"item": "alchemical_coal", "qty": 2}],
        },
        mod,
    )

    reg = Registry()
    reg.add_item("coal", coal)
    reg.add_item("alchemical_coal", alchemical_coal)
    reg.add_item("nova_catalyst", nova_catalyst)

    for item in reg.get_all_items().values():
        item.parse_recipe(reg)

    assert alchemical_coal.parse_emc() == 512
    # (512 * 2) // 2 == 512
    assert nova_catalyst.parse_emc() == 512


def test_cyclic_recipe_raises_error() -> None:
    mod = _make_mod("ee2")
    item_a = ItemBase()
    item_b = ItemBase()

    item_a.parse("item_a", {"recipe": [{"item": "item_b", "qty": 1}]}, mod)
    item_b.parse("item_b", {"recipe": [{"item": "item_a", "qty": 1}]}, mod)

    # Wire a direct cycle via Recipe objects
    rec_a = Recipe().parse([[item_b, 1]])
    rec_b = Recipe().parse([[item_a, 1]])
    item_a.recipe = rec_a
    item_b.recipe = rec_b

    with pytest.raises(CyclicRecipeError):
        item_a.parse_emc()


def test_registry_duplicate_and_missing_item() -> None:
    mod = _make_mod("minecraft")
    stone = ItemBase()
    stone.parse("stone", {"emc": 1}, mod)

    reg = Registry()
    reg.add_item("stone", stone)

    with pytest.raises(DuplicateItemError):
        reg.add_item("stone", stone)

    with pytest.raises(ItemNotFoundError):
        reg.get_item("diamond")


def test_generators_write_expected_files(tmp_path, monkeypatch) -> None:
    monkeypatch.chdir(tmp_path)
    mod = _make_mod("ee2")
    pack = _make_pack()

    dust = ItemEE2()
    dust.parse(
        "covalence_dust_mk1",
        {
            "id": 27542,
            "meta": 0,
            "emc": 4,
            "custom_emc_extras": {
                "num_dusts": 40,
                "dust_tier": 1,
                "add_as_fuel": True,
                "unrepairable": False,
                "add_ore": False,
            },
        },
        mod,
    )

    reg = Registry()
    reg.add_item("covalence_dust_mk1", dust)

    custom_emc_path = CustomEmc().setup(pack).create_file(reg)
    worth_path = EssentialsWorth().setup(pack).create_file(reg)
    items_csv_path = EssentialsItems().setup(pack).create_file(reg)
    tekkit_path = TekkitRestrict().setup(pack).create_file(reg)
    pe_old_path = ProjecteOld().setup(pack).create_file(reg)

    assert custom_emc_path.exists()
    assert "AddEMC 27542,4" in custom_emc_path.read_text(encoding="utf-8")
    assert "AddCovRepairable 27542,40,1" in custom_emc_path.read_text(encoding="utf-8")

    assert worth_path.exists()
    assert "x27542:" in worth_path.read_text(encoding="utf-8")

    assert items_csv_path.exists()
    assert "covalencedustmk1,27542,0" in items_csv_path.read_text(encoding="utf-8")

    assert tekkit_path.exists()
    assert '"27542 4"' in tekkit_path.read_text(encoding="utf-8")

    assert pe_old_path.exists()
    assert "S:ee2:covalence_dust_mk1" in pe_old_path.read_text(encoding="utf-8")


def test_projecte_json_flattening_vs_modern(tmp_path, monkeypatch) -> None:
    monkeypatch.chdir(tmp_path)
    mod = _make_mod("projecte")
    item = ItemBase()
    item.parse("philosophers_stone", {"emc": 1536}, mod)
    item.meta = 0

    reg = Registry()
    reg.add_item("philosophers_stone", item)

    pack_112 = _make_pack(
        modpack_id="pack112", modpack_version="1.0.0", game_version="1.12.2", era="projecte_old"
    )
    file_112 = Projecte().setup(pack_112).create_file(reg)
    assert "projecte:philosophers_stone|0" in file_112.read_text(encoding="utf-8")

    pack_120 = _make_pack(
        modpack_id="pack120", modpack_version="1.0.0", game_version="1.20.1", era="projecte"
    )
    file_120 = Projecte().setup(pack_120).create_file(reg)
    content_120 = file_120.read_text(encoding="utf-8")
    assert '"item": "projecte:philosophers_stone"' in content_120
    assert "|0" not in content_120