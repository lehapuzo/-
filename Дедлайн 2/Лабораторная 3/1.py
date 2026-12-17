fruits = {
    "яблоки": 5,
    "бананы": 3,
    "апельсины": 10,
    "арбузы": 33
}

for fruit, count in fruits.items():
    print(f"За прилавком есть {count} {fruit}")

# Продали 2 яблока
fruits["яблоки"] -= 2

# Ашот украл все арбузы
fruits["арбузы"] = 0

print("\nПосле рабочего дня и ночного визита:")
for fruit, count in fruits.items():
    print(f"За прилавком осталось {count} {fruit}")
