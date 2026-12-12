def calculate():
    print("=== Простой Калькулятор ===")
    print("Доступные операции: +, -, *, /")
    
    try:
        num1 = float(input("Введите первое число: "))
        operation = input("Введите операцию (+, -, *, /): ")
        num2 = float(input("Введите второе число: "))
        
        if operation == '+':
            result = num1 + num2
        elif operation == '-':
            result = num1 - num2
        elif operation == '*':
            result = num1 * num2
        elif operation == '/':
            if num2 == 0:
                print("Ошибка: Деление на ноль!")
                return
            result = num1 / num2
        else:
            print("Неизвестная операция!")
            return
            
        print(f"Результат: {result}")
        
    except ValueError:
        print("Ошибка: Пожалуйста, вводите числа.")

if __name__ == "__main__":
    calculate()