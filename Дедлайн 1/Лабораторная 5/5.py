import random
import string

def generate_random_string(length: int) -> str:
    """Генерирует случайную строку из букв ASCII и цифр."""
    characters = string.ascii_letters + string.digits + string.punctuation + ' '
    random_string = ''.join(random.choice(characters) for i in range(length))
    return random_string

message = input("Введите сообщение: ")
n = int(input("Введите число подстановочных символов n: "))

encoded_message = ''.join(char + generate_random_string(n) for char in message)

print("Кодированное послание:", encoded_message)
