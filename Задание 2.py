def calculate():
    print("Калькулятор")
    print("Введите выражение (для выхода введите 'выход'):")

    while True:
        try:
            expression = input("> ").strip()

            if expression.lower() in ['выход', 'exit', 'quit']:
                print("Выход из калькулятора.")
                break

            if not expression:
                continue

            allowed_chars = set("0123456789+-*/.()% ")
            if not all(c in allowed_chars for c in expression.replace(' ', '')):
                print("Ошибка: недопустимые символы")
                continue

            result = eval(expression)
            print(f"Результат: {result}")

        except ZeroDivisionError:
            print("Ошибка: деление на ноль")
        except Exception as e:
            print(f"Ошибка: {e}")


if __name__ == "__main__":
    calculate()