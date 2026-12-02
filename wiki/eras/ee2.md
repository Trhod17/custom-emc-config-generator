# Mod Item Specification EE2

Each YAML file listed under `configs` maps item names to item definitions:

---

```yaml
log:
    id: 17 #Required
    meta: 0 #Required
    emc: 32 # Must have Either an emc value or a Recipe as shown below
planks:
    id: 5
    meta: 0
    recipe:
        -   item: log
            qty: 1
    qty_from_craft: 4 # Items with a Recipe must have a qty_from_craft {Required}
crafting_table:
    id: 58
    recipe:
        -   item: planks
            qty: 4
    qty_from_craft: 0
    custom_emc_extras:
        num_dusts: 3
        dust_tier: 2
        add_as_fuel: true
```
# Item Fields
* id: Numeric item/block ID used by ID-based configs (CustomEMC.cfg, ModModifications.yml, worth.yml, items.csv).

* meta: Metadata/damage value (defaults to 0 when omitted).

* emc: Base EMC value for the item (defaults to 0 if omitted).

* recipe: List of { item, qty } ingredient entries used to calculate EMC when emc is not pre-set.

* qty_from_craft: Output quantity produced by one craft (defaults to 1; must be a positive integer).

# CustomEMC Extras (custom_emc_extras)
Optional flags under custom_emc_extras for ee2 packs using CustomEMC:

* num_dusts and dust_tier: Emits AddCovRepairable <id>,<num_dusts>,<dust_tier> when both are set.
```yaml
iron_pickaxe:
  #...
    custom_emc_extras:
        # 1 - 8 dusts for the 8 remaining slots in the crafting table
        num_dusts: 3
        # 1 - 3 corresponding to one of the three tiers of covalance dust 
        dust_tier: 1    
```

* add_as_fuel: Boolean (default false); emits AddAsFuel when true.

```yaml
#(Mark an item as fuel for EE2 items e.g Swiftwolfs Rending Gale)
nikolite:
  #...
    custom_emc_extras:
        add_as_fuel: true # Default false
```

* unrepairable: Boolean (default false); emits AddUnrepairable <id> when true.
```yaml
#AddChargedItem (Marks the specified ID as a item that can't be
#repaired with the Talisman of Repair)
nikolite:
  #...
    custom_emc_extras:
        unrepairable: true # Default false
```

* add_ore: Boolean (default false); emits AddOreBlock <id> when true.

```yaml
#(Adds a the block into Equivelent Exchange's Ore block mapping
#for it's pickaxes)
nikolite:
  #...
    custom_emc_extras:
        add_ore: true # Default false
```
