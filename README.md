# EMC Config Generator

Generates EMC and item configuration files for Minecraft modpacks across Equivalent Exchange 2 (`1.0(if version of customemc exists - 1.2.5`), legacy ProjectE (`1.7.10 - 1.9`), and modern ProjectE (`1.12.2 and above`), as well as support for `CustomEMC` functions other than addemc, `TekkitRestrict`, and `Essentials` formats


## Supported ways of modification in minecraft
* CustomEMC (In [mods](mods/1.2.5) folder)(Simply place in modpack mods folder and copy the CustomEmc.cfg in the output directory)
* [Tekkit Restrict](https://dev.bukkit.org/projects/tekkit-restrict)
* ProjectE if using for modpacks 1.7.10 or above

## Project Structure

* `main.py` — CLI entry point supporting `--pack`, `--dry-run`, and `--debug`
* `core/` — Pipeline orchestration (`app.py`), modpack/mod parsers (`modpack.py`), item models (`core/items/`), recipe and EMC logic (`recipe.py`, `itembase.py`), registry (`registry.py`), logging (`logger.py`), and output generators (`core/generators/`).
* `modpacks/` — Modpack definitions (`modpack.yml`) and item YAML files organized by modpack ID.
* `output/` — Generated configuration files grouped by `<modpack_id>/<modpack_version>/<generator>/`.
* `wiki/` — Format specifications and troubleshooting notes.

## Setup

Install dependencies from `requirements.txt`

```bash
pip install -r requirements.txt
```

## Usage
Generate configs for all modpacks in modpacks/:

```Bash
python main.py
```

Run a single modpack with dry-run validation and debug console logging:

```Bash
python main.py --pack tekkitclassic --dry-run --debug
```

Run unit tests:

```Bash
python -m pytest -v
```