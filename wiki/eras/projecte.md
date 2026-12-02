# Mod Item Specification ProjectE 1.10  And Above

Each YAML file listed under `configs` maps item names to item definitions:

---

```yaml
log:
    id: 17 #Optional 1.10 - 1.12.2 does nothing in higher versions
    meta: 0 #Optional 1.10 - 1.12.2 does nothing in higher versions
    emc: 32 # Must have Either an emc value or a Recipe as shown below
birch:
    id: 17
    meta: 2
    emc: 32
planks:
    id: 5
    meta: 0
    recipe:
        -  item: log
           qty: 1
    qty_from_craft: 4 # Items with a Recipe must have a qty_from_craft {Required}
```


# Item Fields

## 1.10 - 1.12.2 Only
* id: Numeric item/block ID used by ID-based configs (custom_emc.cfg).

* meta: Metadata/damage value (defaults to 0 when omitted).

## All Versions
* emc: Base EMC value for the item (defaults to 0 if omitted).

* recipe: List of { item, qty } ingredient entries used to calculate EMC when emc is not pre-set.

* qty_from_craft: Output quantity produced by one craft (defaults to 1; must be a positive integer).