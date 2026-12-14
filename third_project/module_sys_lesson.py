import sys

# print("Версия Python:", sys.version)
# print("Операционная система:", sys.platform)
# print("Путь к файлам:", sys.path)

#
# sys.stdout.write() выводит ровно то, что вы передали, без пробелов и переводов строки — вы полностью контролируете текст.

sys.stdout.write("Сообщение\n") 


# write() возвращает количество записанных символов
message = "Новый заказ: Пицца"
count_symbols = sys.stdout.write(message + "\n")
print(count_symbols, "символов отправлено в поток вывода") 

#
#import sys

# Сохраняем оригинальный поток вывода
original_stdout = sys.stdout

# Открываем файл для записи
log_file = open("заказы.log", "w", encoding="utf-8")

# Перенаправляем вывод в файл
sys.stdout = log_file

# Теперь все print() будут писать в файл, а не на экран
print("Заказ № 1: Пицца, 500 руб.")
print("Заказ № 2: Суши, 800 руб.")
print("Заказ № 3: Бургер, 350 руб.")

# Возвращаем вывод обратно на экран
sys.stdout = original_stdout
log_file.close()

print("Лог заказов сохранён в файл!")  # Это уже на экран 