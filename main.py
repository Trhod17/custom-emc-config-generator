import argparse
import logging
import sys

from core.app import App
from core.logger import log


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate EMC and modpack configuration files."
    )
    parser.add_argument(
        "-p",
        "--pack",
        dest="pack_id",
        help="Process only the specified modpack_id.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Run parsing and EMC calculation without writing output files.",
    )
    parser.add_argument(
        "--debug",
        action="store_true",
        help="Enable debug output in the console logger.",
    )
    return parser.parse_args(argv)


def _enable_console_debug() -> None:
    for handler in log.handlers:
        if not isinstance(handler, logging.FileHandler):
            handler.setLevel(logging.DEBUG)

def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)
    if args.debug:
        _enable_console_debug()

    try:
        app = App()
        result = app.run(pack_id=args.pack_id, dry_run=args.dry_run)
        log.info(
            f"Completed {len(result.modpacks_processed)} modpack(s), "
            f"{result.items_registered} item(s) registered, "
            f"{len(result.files_generated)} file(s) written."
        )
        for pack_id, items in result.zero_emc_items.items():
            log.warning(f"{pack_id}: {len(items)} item(s) resolved to 0 EMC.")
            log.warning(f"{items}")
    except Exception as exc:
        log.error(f"Pipeline failed: {exc}")
        sys.exit(1)


if __name__ == "__main__":
    main()