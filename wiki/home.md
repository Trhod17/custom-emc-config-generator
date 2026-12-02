# Modpack Configuration (`modpack.yml`)

Each modpack directory under `modpacks/` must contain a `modpack.yml` file.

```yaml
#Config Name {Required}
name: Example
#Config Pack ID {Required}
modpack_id: example
#Modpack Version {Required}
modpack_version: 1.0.0
#Game Version {Required}
game_version: 1.2.5
#Era
era: ee2
#List of Mods {Required}
mods:
    #Mod Entry
    minecraft:
        #Mod EMC file names
        configs:
            - minecraft/items
            - minecraft/blocks
            - minecraft/armor
            - minecraft/tools
        #Name {Required}
        name: Minecraft
        #Version {Optional}
        version: 1.2.5
    computercraft:
        configs:
            - computercraft
        name: ComputerCraft
        version: 1.33
generators:
    # {Required}
    # Current Supported Values
    # customemc, tekkitrestrict, essentials, projecte_old, projecte
    - customemc
    - tekkitrestrict
    - essentials
```

# Reference
* name (Required): Human-readable display name for the modpack.

* modpack_id (Required): Identifier used for directory lookup and output paths; use lowercase letters, numbers, and underscores without spaces.

* modpack_version (Required): Version string used in output paths (output/<modpack_id>/<modpack_version>/...).

* game_version (Required): Minecraft version string (for example, 1.2.5, 1.12.2, or 1.20.1).

## era (Required): Selects the item parser class for the pack:

* ee2: Equivalent Exchange 2 era (ItemEE2, including custom_emc_extras)(1.2.5).

* projecte_old: Pre-flattening ProjectE era (ItemPreFlattening)(1.7.10-1.9).

* projecte: Modern ProjectE era (ItemModern)(1.10 and above).

## mods (Required): Map of mod keys to mod definitions:

* configs (Required): List of .yml file paths relative to modpacks/<modpack_id>/ (without the .yml extension).

* name: Display name for logging and output headers (falls back to the mod key if omitted).

* version: Mod version string.

## generators (Required): List of generator names to run for the pack:

* customemc: Writes customemc/CustomEMC.cfg.

* tekkitrestrict: Writes tekkitrestrict/ModModifications.yml.

* essentials: Writes essentials/worth.yml and essentials/items.csv.

* projecte_old: Writes projecte/custom_emc.cfg.

* projecte: Writes projecte/custom_emc.json (includes meta for game_version from 1.10 up to 1.12.2, and mod:item for versions above 1.13).