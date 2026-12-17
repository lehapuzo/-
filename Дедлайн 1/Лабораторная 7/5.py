import math

data = input("Введите выражение через пробел (например: 10 + 5 или 9 /** 2): ").split()
num1 = float(data[0])
op = data[1]
num2 = float(data[2]) if len(data) > 2 else 0

match op:
    case "+":
        print(num1 + num2)
    case "-":
        print(num1 - num2)
    case "*":
        print(num1 * num2)
    case "/":
        if num2 == 0:
            print("Ошибка: деление на ноль")
        else:
            print(num1 / num2)
    case "%":
        if num2 == 0:
            print("Ошибка: деление на ноль")
        else:
            print(num1 % num2)
    case "//":
        if num2 == 0:
            print("Ошибка: деление на ноль")
        else:
            print(num1 // num2)
    case "**":
        print(num1 ** num2)
    case "%%":
        # число 2 процентов от числа 1
        print((num1 * num2) / 100)
    case "/**":
        # корень из числа 1 (поддержка квадратного и n-й степени, если введено num2)
        if num1 < 0:
            print("Ошибка: корень из отрицательного числа")
        elif num2 == 2 or len(data) == 2:
            print(math.sqrt(num1))
        else:
            print(num1 ** (1 / num2))
    case _:
        print("Неизвестная операция")
