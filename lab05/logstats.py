LEVELS = {"DEBUG", "INFO", "WARNING", "ERROR"}


def parse_event(line: str) -> dict:
    parts = line.strip().split(maxsplit=2)
    if len(parts) != 3:
        raise ValueError(f"Ожидалось 3 части, получено {len(parts)}: {line!r}")

    time, level, message = parts
    if level not in LEVELS:
        raise ValueError(f"Незнакомый уровень {level!r}: {line!r}")

    return {
        "time": time,
        "level": level,
        "message": message,
    }


def count_levels(lines: list[str]) -> dict:
    counts = {}
    for line in lines:
        if not line.strip():
            continue
        try:
            level = parse_event(line)["level"]
        except ValueError:
            level = "BROKEN"
        counts[level] = counts.get(level, 0) + 1
    return counts


def top_errors(lines: list[str], n: int) -> list[list]:
    counts = {}
    for line in lines:
        if not line.strip():
            continue
        try:
            event = parse_event(line)
        except ValueError:
            continue
        if event["level"] == "ERROR":
            message = event["message"]
            counts[message] = counts.get(message, 0) + 1

    ordered = []
    while counts:
        best_message = ""
        best_count = 0
        for message in counts:
            count = counts[message]
            if count > best_count:
                best_message = message
                best_count = count
            elif count == best_count and message < best_message:
                best_message = message

        ordered.append([best_message, best_count])
        del counts[best_message]

    return ordered[:n]


def format_report(counts: dict, errors: list[list]) -> str:
    report_lines = ["Отчёт по журналу", ""]
    for level in sorted(counts):
        report_lines.append(f"{level}: {counts[level]}")

    report_lines.append("")
    report_lines.append("Частые ошибки:")
    for message, count in errors:
        report_lines.append(f"- {message} — {count}")

    return "\n".join(report_lines) + "\n"
