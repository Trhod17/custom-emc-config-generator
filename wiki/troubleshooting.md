# Troubleshooting

Common issues when loading modpacks, resolving recipes and EMC values, and generating output files.

## Missing Item or Duplicate Item in Registry

* **Cause:** A recipe references an `item` name not defined in any loaded mod config, or two entries register the same item name within a modpack.
* **Fix:** Check `modpack.yml` to confirm `configs` lists all needed `.yml` files (such as `minecraft/items` and `minecraft/blocks`) and verify item keys are unique across the pack.

## High-Tier or Crafted Items Resolve to `0` EMC

* **Cause:** One or more ingredients in a recipe have `emc: 0` and no recipe of their own, or `qty_from_craft` is higher than the combined ingredient EMC
* **Fix:** Run with `--dry-run --debug` and inspect `logs/debug.log` (or check `RunResult.zero_emc_items`) to see which ingredient contributed `0` EMC. Add base `emc` values to missing raw materials or blocks.

## Circular Recipe Reference (`CyclicRecipeError`)

* **Cause:** Item A's recipe depends directly or indirectly on Item A.
* **Fix:** Remove the cycle in the item `.yml` files so every crafted item resolves down to base items with non-zero EMC or no recipe.

## Missing or Malformed `modpack.yml` Fields

* **Cause:** A required key (`name`, `modpack_id`, `modpack_version`, `game_version`, `era`, `mods`, or `generators`) is missing or `null`.
* **Fix:** Compare your `modpack.yml` against `wiki/home.md` and run `python main.py --pack <modpack_id> --dry-run` to validate loading before writing files.