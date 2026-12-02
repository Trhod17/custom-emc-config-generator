from core.logger import log
from core.recipe import Recipe

class CyclicRecipeError(ValueError):
    """Raised when an item's recipe references itself directly or indirectly."""

class ItemBase:
    def __init__(self):

        self.name = None
        self._raw_recipe = []
        self.recipe: Recipe
        self.emc: int = 0
        self.qty = 1
        self.has_recipe = False
        self.mod = None

    def parse(self, name, data, mod):
        self.name = name
        self.mod = mod.name

        if "emc" in data:
            self.emc = data["emc"]

        if "qty_from_craft" in data:
            self.qty = data["qty_from_craft"]

        if "recipe" in data:
            self._raw_recipe = data["recipe"]
            self.has_recipe = True

    def parse_recipe(self, registry, modpack=None, mod=None) -> None:
        raw_pairs = []
        for raw_item in self._raw_recipe:
            item = registry.get_item(raw_item["item"])
            raw_pairs.append([item, raw_item["qty"]])
        self.recipe = Recipe().parse(raw_pairs, modpack=modpack, mod=mod)

    def parse_emc(self, _visited: set[str] | None = None) -> int:
        if not self.has_recipe:
            log.debug(f"EMC for {self.name} unchanged from {self.emc}")
            return self.emc

        visited = set(_visited) if _visited else set()
        if self.name in visited:
            raise CyclicRecipeError(f"Circular recipe dependency detected at '{self.name}'.")
        visited.add(self.name)

        ingredient_emc = 0
        for ingredient in self.recipe.items:
            sub_item = ingredient.item
            unit_emc = sub_item.emc
            if sub_item.has_recipe and unit_emc == 0:
                unit_emc = sub_item.parse_emc(visited)
            ingredient_emc += unit_emc * ingredient.qty

        if self.qty <= 0:
            raise ValueError(f"Invalid qty_from_craft ({self.qty}) for item '{self.name}'.")

        computed = ingredient_emc // self.qty
        self.emc = self.emc + computed if self.emc else computed
        log.debug(f"Setting EMC for {self.name} to {self.emc}")
        return self.emc



class ItemModern(ItemBase):
    def __init__(self) -> None:
        super().__init__()


class ItemPreFlattening(ItemBase):
    def __init__(self):
        super().__init__()
        self.id = None
        self.meta = 0

    def parse(self, name, data, mod):
        super().parse(name, data, mod)

        self.id = data.get("id",0)
        self.meta = data.get("meta",0)
