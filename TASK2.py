def char_frequency(s: str) -> dict:
    count_char = dict()
    
    for char in s:
        count_char[char] = count_char.get(char,0) + 1
    return count_char

# Тест
s = "abracadabra"
print(char_frequency(s))  # {'a': 5, 'b': 2, 'r': 2, 'c': 1, 'd': 1}
