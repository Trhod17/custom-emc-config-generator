from core.items.item import ItemBase


# from core.recipe import Recipe


class ItemEE2(ItemBase):
    def __init__(self) -> None:
        super().__init__()
        self.id = None
        self.meta = 0
        self.custom_emc_extras = False
        self.num_dusts = None
        self.dust_tier = None
        self.add_as_fuel = False
        self.unrepairable = False
        self.add_ore = False

    def parse(self, name: str, data: dict, mod) -> None:
        super().parse(name, data, mod)
        self.id = data.get("id")
        self.meta = data.get("meta", 0) or 0

        extras = data.get("custom_emc_extras")
        if isinstance(extras, dict) and extras:
            self.custom_emc_extras = True
            if "num_dusts" in extras and "dust_tier" in extras:
                self.num_dusts = extras["num_dusts"]
                self.dust_tier = extras["dust_tier"]
            self.add_as_fuel = bool(extras.get("add_as_fuel", False))
            self.unrepairable = bool(extras.get("unrepairable", False))
            self.add_ore = bool(extras.get("add_ore", False))
