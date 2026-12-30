# === Stage 5: Связи между сущностями ===
# Project: TheaterProps
def get_issue_records(item, issue_log):
    """Получить все записи выдачи для заданного предмета.

    item — объект с полем id (идентификатор предмета).
    issue_log — список записей выдачи, каждая из которых имеет
    поле item_id. Возвращает список записей, где item_id совпадает
    с id переданного предмета, в порядке их следования в issue_log.
    """
    if item is None:
        return []
    item_id = getattr(item, 'id', None)
    return [record for record in issue_log if getattr(record, 'item_id', None) == item_id]


def get_issue_records_by_title(item_title, issue_log):
    """Получить записи выдачи по названию предмета.

    item_title — строка с названием предмета.
    issue_log — список записей выдачи с полем item_name.
    Возвращает список совпавших записей.
    """
    if not item_title:
        return []
    return [record for record in issue_log
            if getattr(record, 'item_name', None) == item_title]


def check_issue_integrity(item, issue_log):
    """Проверить целостность связи предмета с записями выдачи.

    Проверяет, что все записи выдачи для предмета указывают на
    предмет с соответствующим названием и состоянием.
    Возвращает словарь с результатами проверки.
    """
    result = {
        'item_id': getattr(item, 'id', None),
        'item_name': getattr(item, 'name', None),
        'item_category': getattr(item, 'category', None),
        'item_storage': getattr(item, 'storage', None),
        'item_condition': getattr(item, 'condition', None),
        'issue_count': len(get_issue_records(item, issue_log)),
        'integrity_valid': True,
        'issues': [],
    }
    records = get_issue_records(item, issue_log)
    for record in records:
        record_item_name = getattr(record, 'item_name', None)
        record_item_category = getattr(record, 'item_category', None)
        record_item_storage = getattr(record, 'item_storage', None)
        record_item_condition = getattr(record, 'item_condition', None)
        if record_item_name != result['item_name']:
            result['issues'].append(
                'Неверное название предмета в записи выдачи')
        if record_item_category != result['item_category']:
            result['issues'].append('Неверная категория предмета в записи')
        if record_item_storage != result['item_storage']:
            result['issues'].append('Неверное место хранения в записи')
        if record_item_condition != result['item_condition']:
            result['issues'].append('Неверное состояние предмета в записи')
    if not result['issues']:
        result['integrity_valid'] = True
    else:
        result['integrity_valid'] = False
    return result


class TheaterItem:
    """Простой объект предмета для проверки сценариев."""

    def __init__(self, name, category, storage, condition, item_id=None):
        self.name = name
        self.category = category
        self.storage = storage
        self.condition = condition
        self.id = item_id


class IssueRecord:
    """Простая запись выдачи для проверки сценариев."""

    def __init__(self, item_id, item_name, item_category, item_storage,
                 item_condition, issue_id=None):
        self.issue_id = issue_id
        self.item_id = item_id
        self.item_name = item_name
        self.item_category = item_category
        self.item_storage = item_storage
        self.item_condition = item_condition


if __name__ == '__main__':
    item = TheaterItem(
        name='Меч короля Артура',
        category='оружие',
        storage='шкаф А1',
        condition='хорошее',
        item_id=101,
    )
    issue_log = [
        IssueRecord(101, 'Меч короля Артура', 'оружие', 'шкаф А1', 'хорошее', 1),
        IssueRecord(101, 'Меч короля Артура', 'оружие', 'шкаф А1', 'хорошее', 2),
        IssueRecord(102, 'Щит героя', 'оружие', 'шкаф А2', 'среднее', 3),
    ]
    print(check_issue_integrity(item, issue_log))
