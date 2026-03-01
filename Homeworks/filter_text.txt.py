
file_name = "../txt_files/text_lines.txt"
text = """Python-это очень удобный и понятный язык программирования, который помогает решать разные задачи быстро и эффективно.
Я учусь в Codify Academy, где изучаю основы языка программирования Python."""

with open(file_name, 'w', encoding='utf-8') as file:
    file.write(text)

with open(file_name, 'r', encoding='utf-8') as file:
    lines = file.readlines()

filtered_lines = [line.strip() for line in lines if len(line.strip()) > 7]

filtered_file_name = "../txt_files/filtered_lines.txt"
with open(filtered_file_name, 'w', encoding='utf-8') as file:
    for line in filtered_lines:
        file.write(line + "\n")

word_to_count = "Python"
word_count = sum(line.count(word_to_count) for line in lines)

print(f"Отфильтрованные строки записаны в файл '{filtered_file_name}'.")
print(f"Слово '{word_to_count}' встречается {word_count} раз.")
