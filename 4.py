# Запись строк в файл в режиме 'a'
with open("notes.txt", "a", encoding="utf-8") as file:
    while True:
        text = input("Введите строку (пустая — выход): ")
        if not text:
            break
        file.write(text + "\n")


# Функция чтения и вывода всех записей
def read_notes():
    try:
        with open("notes.txt", "r", encoding="utf-8") as file:
            print("\nВсе записи:")
            for i, line in enumerate(file, 1):
                print(f"{i}. {line.strip()}")
    except FileNotFoundError:
        print("Файл notes.txt ещё не создан.")


read_notes()