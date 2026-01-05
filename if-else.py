hours, minutes = input("Введите текущее время суток, пример - 03:15 : ").split(":")

hours = int(hours)
minutes = int(minutes)

if (hours > 24 or hours < 0) or (minutes > 24 or minutes < 0)  :
    print("Часы не могут быть больше 24 и меньше 0\nМинуты не могут быть больше 59 и меньше 0")
    if hours >= 0 and hours < 6:
        print("Сейчас ночь")
    elif hours >= 6 and hours < 12:
        print("Сейчас утро")
    elif hours >= 12 and hours < 18:
        print("Сейчас день")
    elif hours >= 18 and hours < 24:
        print("Сейчас вечер")