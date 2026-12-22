# === Stage 2: Проверка полей ===
# Project: TheaterProps
import re


def normalize_name(raw):
    cleaned = raw.strip()
    if not cleaned:
        return None, "Название предмета не может быть пустым."
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    if len(cleaned) > 100:
        return None, "Название слишком длинное (максимум 100 символов)."
    return cleaned, None


def normalize_category(raw):
    cleaned = raw.strip().lower()
    if not cleaned:
        return None, "Категория не может быть пустой."
    allowed = {"декорация", "одежда", "аксессуар", "инструмент", "прочее"}
    if cleaned not in allowed:
        return None, "Неизвестная категория. Разрешены: декорация, одежда, аксессуар, инструмент, прочее."
    return cleaned, None


def normalize_storage(raw):
    cleaned = raw.strip()
    if not cleaned:
        return None, "Место хранения не может быть пустым."
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    if len(cleaned) > 50:
        return None, "Место хранения слишком длинное (максимум 50 символов)."
    return cleaned, None


def normalize_condition(raw):
    cleaned = raw.strip().lower()
    if not cleaned:
        return None, "Состояние не может быть пустым."
    allowed = {"новый", "исправный", "подержанный", "повреждённый", "битый"}
    if cleaned not in allowed:
        return None, "Неверное состояние. Разрешены: новый, исправный, подержанный, повреждённый, битый."
    return cleaned, None


def validate_item(name, category, storage, condition):
    errors = []
    name, err = normalize_name(name)
    if err:
        errors.append(err)
    category, err = normalize_category(category)
    if err:
        errors.append(err)
    storage, err = normalize_storage(storage)
    if err:
        errors.append(err)
    condition, err = normalize_condition(condition)
    if err:
        errors.append(err)
    if errors:
        return None, errors
    return {"name": name, "category": category, "storage": storage, "condition": condition}, None
