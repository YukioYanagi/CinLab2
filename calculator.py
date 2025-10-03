def simple_calculator():
    """Упрощенная версия калькулятора."""
    operations = {
        '+': lambda x, y: x + y,
        '-': lambda x, y: x - y,
        '*': lambda x, y: x * y,
        '/': lambda x, y: x / y if y != 0 else "Ошибка: Деление на ноль!"
    }
    
    while True:
        try:
            num1 = float(input("Первое число: "))
            operation = input("Операция (+, -, *, /): ")
            num2 = float(input("Второе число: "))
            
            if operation in operations:
                result = operations[operation](num1, num2)
                print(f"Результат: {result}")
            else:
                print("Неверная операция!")
                
        except ValueError:
            print("Ошибка ввода!")
        except KeyboardInterrupt:
            print("\nВыход из калькулятора")
            break

# Запуск: simple_calculator()