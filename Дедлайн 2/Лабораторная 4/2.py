from random import randint

numbers = [randint(1, 100) for _ in range(10)]
even_numbers = [num for num in numbers if num % 2 == 0]
greater_than_50 = [num for num in numbers if num > 50]

print(f"Исходный список из 10 чисел: {numbers}")
print(f"Четные числа: {even_numbers}")
print(f"Числа больше 50: {greater_than_50}")
