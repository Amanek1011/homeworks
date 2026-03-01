import string

text = """
What is Lorem Ipsum?
Lorem Ipsum is simply dummy text of the printing and typesetting industry. Lorem Ipsum has been the industry's standard dummy text ever since the 1500s, when an unknown printer took a galley of type and scrambled it to make a type specimen book. It has survived not only five centuries, but also the leap into electronic typesetting, remaining essentially unchanged. It was popularised in the 1960s with the release of Letraset sheets containing Lorem Ipsum passages, and more recently with desktop publishing software like Aldus PageMaker including versions of Lorem Ipsum.

Why do we use it?
It is a long established fact that a reader will be distracted by the readable content of a page when looking at its layout. The point of using Lorem Ipsum is that it has a more-or-less normal distribution of letters, as opposed to using 'Content here, content here', making it look like readable English. Many desktop publishing packages and web page editors now use Lorem Ipsum as their default model text, and a search for 'lorem ipsum' will uncover many web sites still in their infancy. Various versions have evolved over the years, sometimes by accident, sometimes on purpose (injected humour and the like).
"""

with open('../txt_files/lorem_ipsum.txt', 'w') as file:
    file.write(text)


with open('../txt_files/lorem_ipsum.txt', 'r') as file:
    text = file.read()


text = text.translate(str.maketrans('', '', string.punctuation + ' '))

vowels = 'aeiouAEIOU'
consonants = 'bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ'

vowel_letters = []
consonant_letters = []

for i in text:
    if i in vowels:
        vowel_letters.append(i)
    elif i in consonants:
        consonant_letters.append(i)

with open('../txt_files/vowels.txt', 'w') as vowel_file:
    vowel_file.write(''.join(vowel_letters))

with open('../txt_files/consonants.txt', 'w') as consonant_file:
    consonant_file.write(''.join(consonant_letters))

print("Гласные буквы:", ''.join(vowel_letters))
print("Согласные буквы:", ''.join(consonant_letters))

num_vowels = len(vowel_letters)
num_consonants = len(consonant_letters)
total_letters = num_vowels + num_consonants
num_words = len(text.split())

print("\nСтатистика:")
print(f"Количество гласных: {num_vowels}")
print(f"Количество согласных: {num_consonants}")
print(f"Общее количество букв: {total_letters}")
print(f"Количество слов: {num_words}")




