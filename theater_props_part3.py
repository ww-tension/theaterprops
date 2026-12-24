# === Stage 3: Хранилище в памяти ===
# Project: TheaterProps
TheaterProps.storage.py

from dataclasses import dataclass, field
from typing import Dict, List, Optional, TypeVar

ItemT = TypeVar("ItemT")


@dataclass
class Item:
    name: str
    category: str
    storage_location: str
    condition: str = "good"


class ItemStore:
    """In-memory storage for Item entities."""

    def __init__(self):
        self._items: Dict[str, Item] = {}
        self._order: List[str] = []

    def add(self, item: Item) -> str:
        item_id = str(len(self._items) + 1)
        self._items[item_id] = item
        self._order.append(item_id)
        return item_id

    def get(self, item_id: str) -> Optional[Item]:
        return self._items.get(item_id)

    def list(self) -> List[Item]:
        return [self._items[i] for i in self._order if i in self._items]

    def __len__(self) -> int:
        return len(self._items)


if __name__ == "__main__":
    store = ItemStore()
    sword = Item("Iron Sword", "weapon", "Armory", "mint")
    crown = Item("Gold Crown", "costume", "Wardrobe", "worn")

    sword_id = store.add(sword)
    crown_id = store.add(crown)

    print("Total items:", len(store))
    print("Retrieved:", store.get(sword_id).name)
    print("All items:")
    for item in store.list():
        print(f"  {item.name} [{item.category}] @ {item.storage_location}")

    try:
        store.get("999")
    except Exception:
        print("Missing item handled gracefully")
