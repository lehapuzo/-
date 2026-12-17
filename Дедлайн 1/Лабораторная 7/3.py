text = input("Введите произвольный текст: ")
word = input("Введите слово для поиска: ")

if word in text:
    print(f"Слово '{word}' есть в тексте. Количество вхождений: {text.count(word)}")
else:
    print(f"Слова '{word}' нет в тексте. Количество вхождений: 0")
