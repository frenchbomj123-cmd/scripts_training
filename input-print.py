#Конвертер валют
CURRENCY_LIST = {
    "USD":1,
    "EUR":0.86,
    "RUB": 80.75,
}

input_money = 0.0
input_currency = ""
selected_currency = ""
output_money = 0.0

print("Все валюты и текущий курс",end="\n________________________________\n\n")

for key,value in CURRENCY_LIST.items():
    print(key,value,sep=" -> ")

input_money = float(input("Введите сумму: "))
input_currency = input("Введите вашу валюту: ").upper()
selected_currency = input(f"Введите нужную валюту: ").upper()

if input_currency not in CURRENCY_LIST:
    print(f"Валюта {input_currency} не найдена. Используется USD по умолчанию для вашей валюты.")
    input_currency = "USD"

if selected_currency not in CURRENCY_LIST:
    print(f"Валюта {selected_currency} не найдена. Используется EUR по умолчанию для конвертации.")
    selected_currency = "EUR"

output_money = (input_money / CURRENCY_LIST[input_currency]) * CURRENCY_LIST[selected_currency]
        

print(f"Итог конвертации: \n {input_money} {input_currency} = {round(output_money,2)} {selected_currency}")