# === Stage 4: Удаление и восстановление ===
# Project: TheaterProps
import uuid


class Item:
    def __init__(self, name, category, storage, condition):
        self.id = uuid.uuid4().hex
        self.name = name
        self.category = category
        self.storage = storage
        self.condition = condition
        self.deleted = False

    def soft_delete(self):
        self.deleted = True

    def restore(self):
        self.deleted = False

    def is_available(self):
        return not self.deleted

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'category': self.category,
            'storage': self.storage,
            'condition': self.condition,
            'deleted': self.deleted,
        }


class PropsRepository:
    def __init__(self):
        self._items = {}

    def add(self, item):
        self._items[item.id] = item

    def get(self, item_id):
        return self._items.get(item_id)

    def delete(self, item_id):
        item = self._items.get(item_id)
        if item is not None:
            item.soft_delete()
            return True
        return False

    def restore(self, item_id):
        item = self._items.get(item_id)
        if item is not None:
            item.restore()
            return True
        return False

    def list_available(self):
        return [item for item in self._items.values() if item.is_available()]

    def list_deleted(self):
        return [item for item in self._items.values() if not item.is_available()]
