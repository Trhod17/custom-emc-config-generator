from enum import StrEnum
from pathlib import Path

MODPACKS_DIR = Path("modpacks")
OUTPUT_DIR = Path("output")
LOGS_DIR = Path("logs")

PRE_FLATTENING_MIN_VERSION = "1.10"
PRE_FLATTENING_MAX_VERSION = "1.13"


class Era(StrEnum):
    # Equivalent Exchange 2 Era 1.1 (when CustomEMC modpack support is available) - 1.2.5
    EE2 = "ee2"
    # ProjectE 1.7.10 - 1.12.2
    PROJECTE_OLD = "projecte_old"
    # ProjectE modern
    PROJECTE = "projecte"
