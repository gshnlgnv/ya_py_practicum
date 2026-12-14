# можно без veve

# Открываем файл для записи
with open("расписание.txt", "w", encoding="utf-8") as flight_file:
# Теперь вывод пойдёт не на экран, а в файл
    print("Расписание рейсов на 18 февраля", file=flight_file)
    print("SU123 - 10:05 - Москва", file=flight_file)
    print("BA456 - 11:30 - Лондон", file=flight_file)
    print("AF789 - 13:15 - Париж", file=flight_file)

print("Расписание сохранено в файл!")  # А вот это уже попадёт на табло, а не в файл



# from pathlib import Path

# file_path = Path(__file__).parent / "расписание.txt"

# with open(file_path, "w", encoding="utf-8") as flight_file:
#     print("Расписание рейсов на 18 февраля", file=flight_file)
#     print("SU123 - 10:05 - Москва", file=flight_file)
#     print("BA456 - 11:30 - Лондон", file=flight_file)
#     print("AF789 - 13:15 - Париж", file=flight_file)

# print("Расписание сохранено в файл!")


