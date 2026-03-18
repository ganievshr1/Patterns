from converters import CurrencyConverter

def main():
    try:
        amount = float(input("Введите сумму в USD: "))
        converter = CurrencyConverter()

        for currency in ['RUB', 'EUR', 'GBP', 'CNY']:
            result = converter.convert(amount, currency)
            print(f"{amount} USD → {currency}: {result}")
    except (ValueError, TypeError) as e:
        print(f"Ошибка ввода: {e}")
    except RuntimeError as e:
        print(f"Системная ошибка: {e}")

if __name__ == "__main__":
    main()