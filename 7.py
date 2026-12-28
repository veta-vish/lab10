# Сначала создадим тестовый лог
with open("app.log", "w", encoding="utf-8") as file:
    file.write("2026-10-15 14:23:01 [ERROR] 192.168.1.5 - Database failed\n")
    file.write("2026-10-15 14:24:15 [INFO] 10.0.0.12 - Login successful\n")
    file.write("2026-10-15 14:25:30 [ERROR] 192.168.1.5 - Timeout\n")
    file.write("2026-10-15 14:26:00 [WARNING] 10.0.0.12 - Slow query\n")

try:
    with open("app.log", "r", encoding="utf-8") as src, \
         open("errors.log", "w", encoding="utf-8") as dst:
        for line in src:
            if "ERROR" in line:
                dst.write(line)
    print("Отфильтровано в errors.log")
except FileNotFoundError:
    print("Файл app.log не найден")