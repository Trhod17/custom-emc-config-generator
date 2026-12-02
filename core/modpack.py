from pathlib import Path

import yaml

from core.constants import MODPACKS_DIR
from core.logger import log


class ModPackConfigError(ValueError):
    """Raised when a modpack configuration is missing required fields."""

class ModPack:
    def __init__(self) -> None:
        self.name: str | None = None
        self.modpack_id: str | None = None
        self.modpack_version: str | None = None
        self.game_version: str | None = None
        self.era: str | None = None
        self.mods: dict[str, Mod] = {}
        self.generators: list[str] = []

    @staticmethod
    def _required(data: dict, key: str):
        if not isinstance(data, dict) or data.get(key) is None:
            raise ModPackConfigError(f"modpack.yml missing required element: {key}")
        return data[key]

    def parse(self, data: dict) -> "ModPack":
        self.name = self._required(data, "name")
        self.modpack_id = self._required(data, "modpack_id")
        self.game_version = self._required(data, "game_version")
        self.modpack_version = data.get("modpack_version")
        self.generators = self._required(data, "generators")
        self.era = self._required(data, "era")

        raw_mods = self._required(data, "mods")
        self.mods = {}
        for mod_name, mod_data in raw_mods.items():
            log.debug(mod_name)
            mod = Mod()
            mod.parse(mod_name, mod_data, self.modpack_id)
            self.mods[mod_name] = mod

        return self


class Mod:
    def __init__(self) -> None:
        self.name: str | None = None
        self.modid: str | None = None
        self.version: str | None = None
        self.items: list[dict] = []

    def parse(self, name: str, data: dict, modpack_id: str) -> None:
        self.name = name
        self.version = data.get("version")
        self.modid = data.get("modid")
        self.items = []

        for config_name in data.get("configs", []):
            config_path = MODPACKS_DIR / modpack_id / f"{config_name}.yml"
            if config_path.is_file():
                with config_path.open("r", encoding="utf-8") as stream:
                    objs = yaml.safe_load(stream)
                if objs:
                    self.items.append(objs)
            else:
                log.warning(f"Mod file missing: {config_path}")
