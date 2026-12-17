a, b, c = map(int, input("Введите 3 целых числа через пробел: ").split())

# Пункт 2 и 3
prod1 = a * b
prod2 = b * c
prod3 = c * a

# Пункт 4 и 5
pow_a = a ** 4
mod_bc = b % c
div_ca = c // prod1  # целочисленное деление 3-го числа на 1-е промежуточное (prod1)

# Пункт 6
print("a * b =", prod1)
print("b * c =", prod2)
print("c * a =", prod3)
print("a ** 4 =", pow_a)
print("b % c =", mod_bc)
print("c // (a * b) =", div_ca)
print("Сумма новых промежуточных переменных =", pow_a + mod_bc + div_ca)
