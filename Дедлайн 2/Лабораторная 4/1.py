grades = []

grades.append(5)
grades.append(4)
grades.append(3)
grades.append(5)
grades.append(2)

print(f"Текущие оценки: {grades}")

# Удаляем первую и последнюю оценку
grades.pop(0)
grades.pop(-1)

average = sum(grades) / len(grades)

print(f"Средний балл: {round(average, 1)}")
print(f"Итоговые оценки: {grades}")
