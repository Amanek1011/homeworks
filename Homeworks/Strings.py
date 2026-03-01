import string

text = 'Пример: "Это, текст с пробелами, знаками препинания!"'

result = ''.join(char for char in text if char not in string.punctuation and char not in string.whitespace and char not in '"\'')

print(result)