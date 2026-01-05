string = input("Введите строку для анализа: ")

print(f"1)Первый символ строки: {string[0]}\n\n Последний символ строки: {string[len(string)-1]}")
print(f"2)Текст в другом регистре: {string.swapcase()}")

find_char = input("Какой символ нужно найти: ").lower()

count = 0
for char in string.lower():
    if char == find_char:
        count+=1

print(f"Количество найденных символов: {count}")