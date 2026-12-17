import ctypes
import os
import platform
import requests

# 1. Загружаем библиотеку C++ в зависимости от ОС
lib_name = "converter.dll" if platform.system() == "Windows" else "converter.so"
lib_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), lib_name)

cpp_lib = ctypes.CDLL(lib_path)

# Указываем типы аргументов и возвращаемого значения для функции из C++
cpp_lib.convert_currency.argtypes = [ctypes.c_double, ctypes.c_double, ctypes.c_double]
cpp_lib.convert_currency.restype = ctypes.c_double

# 2. Функция получения актуальных курсов с API ЦБ РФ
def get_exchange_rates():
    url = "https://cbr-xml-daily.ru/daily_json.js"
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
        
        # Добавляем рубль как базовую валюту с курсом 1.0
        rates = {"RUB": 1.0}
        for code, info in data["Valute"].items():
            # Учитываем номинал (например, курс за 100 иен приводим к 1 иене)
            rates[code] = info["Value"] / info["Nominal"]
            
        return rates
    except requests.RequestException as e:
        print(f"Ошибка при получении данных от API: {e}")
        return None

# 3. Основная логика
def main():
    print("Загрузка актуальных курсов валют...")
    rates = get_exchange_rates()
    if not rates:
        return

    print("Доступные валюты (пример): RUB, USD, EUR, CNY, KZT, JPY")
    
    try:
        from_curr = input("Из какой валюты переводим (код): ").strip().upper()
        to_curr = input("В какую валюту переводим (код): ").strip().upper()
        amount = float(input("Введите сумму: "))

        if from_curr not in rates or to_curr not in rates:
            print("Ошибка: Неизвестный код валюты.")
            return

        # Вызываем функцию из C++ для расчета
        result = cpp_lib.convert_currency(amount, rates[from_curr], rates[to_curr])
        
        print(f"\nРезультат: {amount:.2f} {from_curr} = {result:.2f} {to_curr}")
        
    except ValueError:
        print("Ошибка: Введите корректное число для суммы.")

if __name__ == "__main__":
    main()
