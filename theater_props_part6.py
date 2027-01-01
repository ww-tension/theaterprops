# === Stage 6: Сортировка записей ===
# Project: TheaterProps
import datetime


class SortableProps:
    def __init__(self, name, category, storage, condition):
        self.name = name
        self.category = category
        self.storage = storage
        self.condition = condition
        self.created_at = datetime.datetime.now()

    def sort_key(self, reverse=False):
        return (
            self.name.casefold(),
            self.created_at,
        ) if not reverse else (
            self.name.casefold(),
            self.created_at,
        )


def sort_by_name(props, reverse=False):
    return sorted(props, key=SortableProps.sort_key, reverse=reverse)


def sort_by_created(props, reverse=False):
    return sorted(
        props,
        key=lambda item: item.created_at,
        reverse=reverse,
    )


def sort_props(props, by="name", reverse=False):
    if by == "name":
        return sort_by_name(props, reverse=reverse)
    if by == "created":
        return sort_by_created(props, reverse=reverse)
    raise ValueError("Неподдерживаемое поле для сортировки: {}".format(by))


if __name__ == "__main__":
    sample = [
        SortableProps("Меч", "оружие", "арсенал", "новый"),
        SortableProps("Трон", "декор", "сцена", "средний"),
        SortableProps("Зелье", "магия", "лаборатория", "новый"),
    ]

    print("По названию (возр.):")
    for p in sort_props(sample, by="name"):
        print(p.name)

    print("По названию (убыв.):")
    for p in sort_props(sample, by="name", reverse=True):
        print(p.name)

    print("По дате создания (возр.):")
    for p in sort_props(sample, by="created"):
        print(p.name)
