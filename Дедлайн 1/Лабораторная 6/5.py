text = input("Введите произвольный текст: ")
word = input("Введите слово для поиска: ")

count = text.count(word)
first_index = text.find(word)
cleaned_text = text.replace(word, "")

print("Количество встреченных слов:", count)
print("Индекс первого встреченного слова:", first_index)
print("Строка без указанного слова:", cleaned_text)
