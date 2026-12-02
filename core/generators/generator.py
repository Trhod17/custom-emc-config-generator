from pathlib import Path
from typing import Iterable

from core.constants import OUTPUT_DIR


class Generator:
    def __init__(self) -> None:
        self.output_file_name: str | None = None
        self.pack = None

    def setup(self, pack):
        self.pack = pack
        return self

    def create_file(self, registry) -> Path:
        raise NotImplementedError

    def prepare_output_path(self, subfolder: str) -> Path:
        if self.pack is None or not self.output_file_name:
            raise ValueError("Generator requires 'pack' and 'output_file_name' before writing.")
        output_dir = (
            OUTPUT_DIR
            / str(self.pack.modpack_id)
            / str(self.pack.modpack_version)
            / subfolder
        )
        output_dir.mkdir(parents=True, exist_ok=True)
        return output_dir / self.output_file_name

    def write_text(self, subfolder: str, lines: Iterable[str]) -> Path:
        target = self.prepare_output_path(subfolder)
        with target.open("w", encoding="utf-8") as handle:
            handle.writelines(lines)
        return target

    @staticmethod
    def get_path(modpack_id, version, path) -> str:
        return f"output/{modpack_id}/{version}/{path}/"