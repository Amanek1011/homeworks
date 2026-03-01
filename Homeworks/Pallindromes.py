

numbers = [121, 123, 454, 34543, 567, 101, 202, 78987, 89098, 12321, 67876, 456]
print(list(filter(lambda x: str(x) == str(x)[::-1], numbers)))
