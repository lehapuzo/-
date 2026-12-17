text = input("Введите произвольный текст: ")
str1, str2 = input("Введите строку1 и строку2 через пробел: ").split()

formatted_text = text.replace(str1, str2)
print(formatted_text)
