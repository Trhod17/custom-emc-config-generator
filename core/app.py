from dataclasses import dataclass, field
from pathlib import Path
import yaml

from core.constants import MODPACKS_DIR, Era
from core.generators.customemc import CustomEmc
from core.generators.essentials import EssentialsItems, EssentialsWorth
from core.generators.generator import Generator
from core.generators.projecte import Projecte, ProjecteOld
from core.generators.tekkitrestrict import TekkitRestrict
from core.items.itemee2 import ItemEE2
from core.items.item import ItemModern, ItemPreFlattening
from core.logger import log
from core.modpack import ModPack
from core.registry import Registry

ERA_ITEM_CLASSES = {
    Era.EE2.value: ItemEE2,
    Era.PROJECTE_OLD.value: ItemPreFlattening,
    Era.PROJECTE.value: ItemModern,
}

GENERATOR_SPECS: dict[str, list[tuple[type[Generator], str]]] = {
    "customemc": [(CustomEmc, "CustomEMC.cfg")],
    "tekkitrestrict": [(TekkitRestrict, "ModModifications.yml")],
    "essentials": [
        (EssentialsWorth, "worth.yml"),
        (EssentialsItems, "items.csv"),
    ],
    "projecte_old": [(ProjecteOld, "custom_emc.cfg")],
    "projecte": [(Projecte, "custom_emc.json")],
}


@dataclass
class RunResult:
    modpacks_processed: list[str] = field(default_factory=list)
    items_registered: int = 0
    zero_emc_items: dict[str, list[str]] = field(default_factory=dict)
    files_generated: list[Path] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    dry_run: bool = False


class App:
    def __init__(self) -> None:
        self._modpacks: dict[str, ModPack] = {}
        self._registries: dict[str, Registry] = {}

    @staticmethod
    def read_yaml_file(filename: str | Path) -> dict:
        path = Path(filename)
        with path.open("r", encoding="utf-8") as f:
            return yaml.safe_load(f) or {}

    def run(self, pack_id: str | None = None, dry_run: bool = False) -> RunResult:
        result = RunResult(dry_run=dry_run)

        self.load_modpacks(pack_id=pack_id)
        result.modpacks_processed = list(self._modpacks.keys())

        self.create_modpack_registries()
        result.items_registered = self.register_mods()

        self.process_recipes()
        result.zero_emc_items = self.process_emc()

        if not dry_run:
            result.files_generated = self.run_generators(result.warnings)

        return result

    def load_modpacks(self, pack_id: str | None = None) -> None:
        self._modpacks = {}
        for modpack_dir in MODPACKS_DIR.iterdir():
            modpack_file = modpack_dir / "modpack.yml"
            if modpack_dir.is_dir() and modpack_file.is_file():
                data = self.read_yaml_file(modpack_file)
                loaded_id = data.get("modpack_id")
                if pack_id and loaded_id != pack_id:
                    continue
                modpack = ModPack().parse(data)
                self._modpacks[modpack.modpack_id] = modpack

        if pack_id and pack_id not in self._modpacks:
            raise ValueError(f"Modpack '{pack_id}' not found in {MODPACKS_DIR}.")

    def create_modpack_registries(self) -> None:
        self._registries = {
            modpack_id: Registry() for modpack_id in self._modpacks
        }

    def register_mods(self) -> int:
        total_items = 0
        for pack_id, pack in self._modpacks.items():
            log.info(f"Registering Mods for {pack_id}")
            registry = self._registries[pack_id]
            for mod in pack.mods.values():
                total_items += self._register_items(registry, mod, pack)
        return total_items

    @staticmethod
    def _create_item(item_type, name: str, item_data: dict, mod):
        item = item_type()
        item.parse(name, item_data, mod)
        return item

    def _register_items(self, registry: Registry, mod, pack: ModPack) -> int:
        item_cls = ERA_ITEM_CLASSES.get(pack.era)
        if item_cls is None:
            raise ValueError(
                f"Unsupported era '{pack.era}' for modpack '{pack.modpack_id}'."
            )

        count = 0
        for item_list in mod.items:
            for name, item_data in item_list.items():
                item = self._create_item(item_cls, name, item_data, mod)
                registry.add_item(name, item)
                count += 1
                log.debug(f"Registered Item {name} from {mod.name}")
        return count

    def process_recipes(self) -> None:
        for pack_id, pack in self._modpacks.items():
            registry = self._registries[pack_id]
            log.info(f"Processing Recipes for {pack_id}")
            for item in registry.get_all_items().values():
                mod_obj = pack.mods.get(item.mod)
                log.debug(
                    f"Parsing Recipe for {item.name} from {item.mod} in {pack.name}"
                )
                item.parse_recipe(registry, modpack=pack, mod=mod_obj)

    def process_emc(self) -> dict[str, list[str]]:
        zero_emc: dict[str, list[str]] = {}
        for pack_id in self._modpacks:
            log.info(f"Calculating EMC for {pack_id}")
            pack_zeros: list[str] = []
            for item in self._registries[pack_id].get_all_items().values():
                emc = item.parse_emc()
                if emc == 0:
                    pack_zeros.append(item.name)
            if pack_zeros:
                zero_emc[pack_id] = pack_zeros
        return zero_emc

    def run_generators(self, warnings: list[str] | None = None) -> list[Path]:
        generated_files: list[Path] = []
        for pack_id, pack in self._modpacks.items():
            for gen_name in pack.generators:
                specs = GENERATOR_SPECS.get(gen_name)
                if not specs:
                    msg = f"Unknown generator '{gen_name}' for {pack_id}; skipping."
                    log.warning(msg)
                    if warnings is not None:
                        warnings.append(msg)
                    continue
                for gen_cls, filename in specs:
                    output_path = self.run_generator(gen_cls(), gen_name, filename, pack)
                    generated_files.append(output_path)
        return generated_files

    def run_generator(
        self, generator: Generator, name: str, filename: str, pack: ModPack
    ) -> Path:
        log.info(f"Printing {name.capitalize()} {filename} for {pack.modpack_id}")
        configured = generator.setup(pack)
        configured.create_file(self._registries[pack.modpack_id])
        folder = "projecte" if name == "projecte_old" else name
        return (
            Path("output")
            / pack.modpack_id
            / str(pack.modpack_version)
            / folder
            / filename
        )