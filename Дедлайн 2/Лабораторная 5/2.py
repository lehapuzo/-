students = [
    ("Анна", 21, 4.5),
    ("Петр", 22, 4.2),
    ("Мария", 19, 4.8),
    ("Иван", 20, 3.9),
    ("Елена", 23, 4.6)
]

print("Студенты старше 20 лет:")
for name, age, gpa in students:
    if age > 20:
        print(f"- {name} ({age}), средний балл: {gpa}")

best_student = max(students, key=lambda s: s[2])
print(f"\nЛучший студент: {best_student[0]}, средний балл: {best_student[2]}")

sorted_students = sorted(students, key=lambda s: s[0])
print("\nОтсортированный список по имени:")
for name, age, gpa in sorted_students:
    print(f"- {name} ({age}), средний балл: {gpa}")

