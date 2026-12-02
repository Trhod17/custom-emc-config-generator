from core.generators.generator import Generator
from core.modpack import ModPack
from core.generators.projecte import HEADER

class TekkitRestrict(Generator):
    def __init__(self) -> None:
        super().__init__()
        self.output_file_name = "ModModifications.yml"
        self.pack: ModPack | None = None

    def create_file(self, registry):
        lines = [HEADER, "SetEMC:\n"]
        for item in registry.get_all_items().values():
            emc_val = int(round(item.emc, 0))
            meta = getattr(item, "meta", 0)
            target = f"{item.id}:{meta}" if meta else f"{item.id}"
            lines.append(f'- "{target} {emc_val}"\n')
        return self.write_text("tekkitrestrict", lines)