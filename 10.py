def safe_read(filename: str) -> list:
    """Читает файл. При ошибке возвращает пустой список, не падая."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.readlines()
    except FileNotFoundError:
        print(f"Файл {filename} не найден.")
        return []
    except PermissionError:
        print(f"Нет прав на чтение файла {filename}.")
        return []
    except Exception as e:
        print(f"Ошибка при чтении {filename}: {e}")
        return []


# Проверка
lines = safe_read("app.log")
print(f"Прочитано строк: {len(lines)}")

empty = safe_read("no_such_file.txt")
print(empty)  # []