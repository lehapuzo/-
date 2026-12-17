def is_palindrome(text: str) -> bool:
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


print(is_palindrome("топот"))
print(is_palindrome("python"))
print(is_palindrome("Топот"))
