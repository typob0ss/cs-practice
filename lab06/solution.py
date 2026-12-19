def count_by_extension(paths: list[str]) -> dict[str, int]:
    extensions = {}
    for path in paths:
        name = path.split("/")[-1]
        dot = name.rfind(".")
        # Начальная точка в .gitignore не обозначает расширение.
        if dot > 0:
            extension = name[dot + 1:].lower()
        else:
            extension = ""
        extensions[extension] = extensions.get(extension, 0) + 1
    return extensions


def deepest_path(paths: list[str]) -> str:
    if not paths:
        return ""
    best_path = paths[0]
    best_depth = best_path.count("/")
    for path in paths:
        depth = path.count("/")
        if depth > best_depth:
            best_path = path
            best_depth = depth
        elif depth == best_depth and path < best_path:
            best_path = path
    return best_path


def human_size(n_bytes: int) -> str:
    units = ["Б", "КБ", "МБ", "ГБ", "ТБ"]
    if n_bytes < 1024:
        return f"{n_bytes} Б"
    size = n_bytes
    unit = 0
    while size >= 1024 and unit < len(units) - 1:
        size /= 1024
        unit += 1
    return f"{size:.1f} {units[unit]}"
