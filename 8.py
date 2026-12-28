stats = {"ERROR": 0, "WARNING": 0, "INFO": 0}

try:
    with open("app.log", "r", encoding="utf-8") as file:
        for line in file:
            for level in stats:
                if level in line:
                    stats[level] += 1
except FileNotFoundError:
    print("Файл app.log не найден")

# Вывод в консоль
print("Статистика:")
for level, count in stats.items():
    print(f"{level}: {count}")

# Сохранение в report.txt
with open("report.txt", "w", encoding="utf-8") as file:
    for level, count in stats.items():
        file.write(f"{level}: {count}\n")

print("Отчёт сохранён в report.txt")