from core.logger import log


class DuplicateItemError(ValueError):
    """Raised when an item name is already registered."""


class ItemNotFoundError(KeyError):
    """Raised when a referenced recipe item does not exist in the registry."""


class Registry:
    def __init__(self) -> None:
        self._items: dict[str, object] = {}

    def add_item(self, name: str, item: object) -> None:
        if name in self._items:
            existing = self._items[name]
            existing_mod = getattr(existing, "mod", "unknown")
            new_mod = getattr(item, "mod", "unknown")
            raise DuplicateItemError(
                f"Item '{name}' from '{new_mod}' already exists in registry from '{existing_mod}'."
            )
        self._items[name] = item

    def get_item(self, name: str) -> object:
        if name not in self._items:
            log.error(f"Could not find item: {name}")
            raise ItemNotFoundError(f"Could not find item: {name}")
        return self._items[name]

    def get_all_items(self) -> dict[str, object]:
        return self._items
