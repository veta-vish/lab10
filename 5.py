import random

# 1. Создаём numbers.txt со случайными числами
with open("numbers.txt", "w", encoding="utf-8") as file:
    for _ in range(10):
        file.write(str(random.randint(1, 100)) + "\n")

# 2. Читаем файл и считаем сумму/среднее
numbers = []
try:
    with open("numbers.txt", "r", encoding="utf-8") as file:
        for line in file:
            try:
                numbers.append(float(line.strip()))
            except ValueError:
                print("Пропущено:", line.strip())
except FileNotFoundError:
    print("Файл numbers.txt не найден")

# 3. Записываем результат в result.txt
if numbers:
    total = sum(numbers)
    avg = total / len(numbers)

    with open("result.txt", "w", encoding="utf-8") as file:
        file.write(f"Сумма: {total}\n")
        file.write(f"Среднее: {avg:.2f}\n")

    print("Результат записан в result.txt")