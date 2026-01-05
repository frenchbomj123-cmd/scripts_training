number = int(input("Введите число: "))

for i in range(1, number+1):
    if number % i == 0:
        print(i)