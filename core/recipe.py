from dataclasses import dataclass, field
from typing import Any, Iterator

from core.logger import log


@dataclass
class RecipeItem:
    item: Any
    qty: int
    has_recipe: bool = True
    modpack: Any = None
    mod: Any = None

    def __post_init__(self) -> None:
        if isinstance(self.qty, bool) or not isinstance(self.qty, int) or self.qty <= 0:
            raise ValueError(
                f"Recipe ingredient {self.item.name} quantity must be a positive integer, got {self.qty!r}, from {self.modpack.name}, from {self.mod.name}."
            )

    def parse(
        self,
        item: Any,
        qty: int,
        modpack: Any = None,
        mod: Any = None,
    ) -> "RecipeItem":
        self.item = item
        self.qty = qty
        self.modpack = modpack
        self.mod = mod
        self.__post_init__()
        return self


@dataclass
class Recipe:
    items: list[RecipeItem] = field(default_factory=list)
    modpack: Any = None
    mod: Any = None

    def parse(
        self,
        data: list[Any],
        modpack: Any = None,
        mod: Any = None,
    ) -> "Recipe":
        self.modpack = modpack
        self.mod = mod
        self.items = []

        pack_label = (
            getattr(modpack, "modpack_id", None)
            or getattr(modpack, "name", None)
            or "unknown_pack"
        )
        mod_label = getattr(mod, "name", None) or str(mod) if mod is not None else "unknown_mod"

        for entry in data:
            if isinstance(entry, RecipeItem):
                entry.modpack = modpack
                entry.mod = mod
                self.items.append(entry)
                ing_name = getattr(entry.item, "name", entry.item)
                log.debug(
                    f"[{pack_label} | {mod_label}] Added recipe ingredient: {ing_name} x{entry.qty}"
                )
            elif isinstance(entry, (list, tuple)) and len(entry) == 2:
                recipe_item = RecipeItem(
                    item=entry[0],
                    qty=entry[1],
                    modpack=modpack,
                    mod=mod,
                )
                self.items.append(recipe_item)
                ing_name = getattr(entry[0], "name", entry[0])
                log.debug(
                    f"[{pack_label} | {mod_label}] Added recipe ingredient: {ing_name} x{entry[1]}"
                )
            else:
                raise ValueError(f"Invalid recipe entry: {entry!r}")

        log.debug(
            f"[{pack_label} | {mod_label}] Parsed recipe with {len(self.items)} ingredient(s)."
        )
        return self

    def is_empty(self) -> bool:
        return len(self.items) == 0

    def __iter__(self) -> Iterator[RecipeItem]:
        return iter(self.items)

    def __len__(self) -> int:
        return len(self.items)