# Modpack Layout

---
## Directory Layout

Modpacks live under `modpacks/<modpack_id>/`, with each mod's item definitions stored as `.yml` files referenced by `configs` in [`modpack.yml`](home.md):

```text
modpacks/
└── examplepack/
    ├── modpack.yml
    ├── examplemod2.yml
    └── examplemod/
        ├── items.yml
        ├── blocks.yml
        └── tools.yml
```
