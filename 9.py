FILENAME = "tasks.txt"


def load_tasks():
    """Читает задачи из файла в список строк."""
    try:
        with open(FILENAME, "r", encoding="utf-8") as file:
            return [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        return []


def save_tasks(tasks):
    """Сохраняет список задач в файл."""
    with open(FILENAME, "w", encoding="utf-8") as file:
        for task in tasks:
            file.write(task + "\n")


def show_tasks(tasks):
    if not tasks:
        print("Список задач пуст.")
        return
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")


tasks = load_tasks()

while True:
    print("\n1 — показать  2 — добавить  3 — выполнить  0 — выход")
    choice = input("Выбор: ")

    if choice == "1":
        show_tasks(tasks)

    elif choice == "2":
        text = input("Задача: ")
        tasks.append(f"[ ] {text}")
        save_tasks(tasks)
        print("Добавлено.")

    elif choice == "3":
        show_tasks(tasks)
        num = input("Номер выполненной задачи: ")
        try:
            idx = int(num) - 1
            if 0 <= idx < len(tasks):
                tasks[idx] = tasks[idx].replace("[ ]", "[X]", 1)
                save_tasks(tasks)
                print("Отмечено как выполненное.")
            else:
                print("Нет такой задачи.")
        except ValueError:
            print("Введите число.")

    elif choice == "0":
        break

    else:
        print("Неверный выбор.")