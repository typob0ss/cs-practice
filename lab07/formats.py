import json


def csv_to_records(text: str) -> list[dict]:
    data = []
    lines = text.splitlines()
    if not lines:
        return data

    head, *lines = lines
    head = head.split(",")
    for line in lines:
        if not line.strip():
            continue
        line = line.split(",")
        record = {}
        for i in range(len(head)):
            record[head[i].strip()] = line[i].strip()
        data.append(record)
    return data


def _parse_value(value: str):
    if value.lower() in ("true", "yes"):
        return True
    if value.lower() in ("false", "no"):
        return False

    # Сначала пробуем целое число, затем дробное.
    try:
        return int(value)
    except ValueError:
        try:
            return float(value)
        except ValueError:
            return value


def parse_settings(lines: list[str]) -> dict:
    records = {}
    list_key = None
    for line in lines:
        line = line.split("#", 1)[0].strip()
        if not line:
            continue

        if line.startswith("- "):
            value = line[2:].strip()
            records[list_key].append(_parse_value(value))
            continue

        # Делим только по первому двоеточию: остальные могут быть в тексте.
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if value == "":
            records[key] = []
            list_key = key
        else:
            records[key] = _parse_value(value)
            list_key = None
    return records


def merge_by_key(rows: list[dict], extra: dict, key: str = "id") -> list[dict]:
    """Дополняет записи из справочника, сохраняя приоритет самой записи."""
    data = []
    for row in rows:
        combined = extra.get(row[key], {}).copy()
        combined.update(row)
        data.append(combined)
    return data


def records_to_json(records: list[dict]) -> str:
    return json.dumps(records, ensure_ascii=False, indent=2, sort_keys=True)