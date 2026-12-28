import csv

# Сначала создадим тестовый CSV (если файла ещё нет)
with open("grades.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["ФИО", "Предмет", "Оценка"])
    writer.writerow(["Иванов И.И.", "Математика", 5])
    writer.writerow(["Иванов И.И.", "Физика", 4])
    writer.writerow(["Петрова А.С.", "Математика", 5])
    writer.writerow(["Петрова А.С.", "Информатика", 5])
    writer.writerow(["Сидоров П.П.", "Физика", 3])

# Читаем CSV и считаем средний балл
grades = {}  # ФИО -> [список оценок]

try:
    with open("grades.csv", "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            name = row["ФИО"]
            grade = int(row["Оценка"])
            grades.setdefault(name, []).append(grade)
except FileNotFoundError:
    print("Файл grades.csv не найден")

print("Средний балл:")
for name, marks in grades.items():
    print(f"{name}: {sum(marks) / len(marks):.2f}")