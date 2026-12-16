# === Stage 1: Каркас модуля ===
# Project: TheaterProps
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Item:
    name: str
    category: str
    storage: str
    condition: str = "good"


def create_demo_records() -> list:
    return [
        Item("Меч", "оружие", "Гнездо оружейника", "good"),
        Item("Корона", "парфюмерия", "Шкаф королей", "damaged"),
        Item("Зелье", "аптека", "Полка с зельями", "good"),
    ]


def main() -> None:
    records = create_demo_records()
    print("Театр реквизита")
    print("=" * 30)
    for record in records:
        print(record.name, record.category, record.storage, record.condition)
    print("=" * 30)


if __name__ == "__main__":
    main()
