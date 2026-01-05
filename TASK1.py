def reverse_words(s: str) -> str:
    reverse_word = s.split()[::-1]
    reverse_word = " ".join(reverse_word)
    return reverse_word

# Тест
s = "Hello world from Python"
print(reverse_words(s))  # "Python from world Hello"