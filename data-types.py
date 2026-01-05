# Анализатор текста

string = input("Введите строку: ")

print(f"1) Длина этой строки: {len(string)}")

substring = input("Какое слово нужно найти: ")

if substring in string.split(" "):
    print("Данное слово есть в строке")
else:
    print("Такого слова в строке нет")

print(f"Строка в другом регистре: {string.swapcase()}")