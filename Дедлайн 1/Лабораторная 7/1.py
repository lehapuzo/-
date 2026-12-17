direction = input("Введите направление (left, right, straight, back): ").strip().lower()

match direction:
    case "left":
        print("Иду влево")
    case "right":
        print("Иду вправо")
    case "straight":
        print("Иду прямо")
    case "back":
        print("Иду назад")
    case _:
        print("Неправильное направление")
