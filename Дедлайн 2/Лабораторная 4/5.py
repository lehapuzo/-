import string
from collections import Counter

print("Введите текст (для завершения ввода нажмите Enter на пустой строке):")
lines = []
while True:
    line = input()
    if line == "":
        break
    lines.append(line)

full_text = " ".join(lines)
cleaned_text = full_text.translate(str.maketrans("", "", string.punctuation)).lower()
words = cleaned_text.split()

if not words:
    print("Текст не содержит слов.")
else:
    longest_word = max(words, key=len)
    shortest_word = min(words, key=len)
    avg_length = sum(len(w) for w in words) / len(words)
    top_5 = Counter(words).most_common(5)

    print(f"\nСамое длинное слово: {longest_word}")
    print(f"Самое короткое слово: {shortest_word}")
    print(f"Средняя длина: {round(avg_length, 1)}")
    print(f"Топ-5 слов: {top_5}")
