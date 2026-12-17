colors = {
    "красный": (255, 0, 0),
    "зеленый": (0, 255, 0),
    "синий": (0, 0, 255),
    "желтый": (255, 255, 0),
    "белый": (255, 255, 255),
    "черный": (0, 0, 0)
}

# Смешивание двух цветов (среднее арифметическое по каждому каналу RGB)
c1 = colors["красный"]
c2 = colors["синий"]
mixed_color = tuple((a + b) // 2 for a, b in zip(c1, c2))

# Инвертирование цвета (255 минус значение каждого канала)
target_color = colors["желтый"]
inverted_color = tuple(255 - channel for channel in target_color)

print(f"Красный + Синий = {mixed_color}")
print(f"Инверсия желтого {target_color} = {inverted_color}")
