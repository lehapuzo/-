def simple_calculator(a: float, b: float, operator: str) -> float | str:
    match operator:
        case "+":
            return a + b
        case "-":
            return a - b
        case "*":
            return a * b
        case "/":
            if b == 0:
                return "Ошибка: деление на ноль"
            return a / b
        case _:
            return "Неизвестный оператор"


result = simple_calculator(10, 5, '*')
print(result)
