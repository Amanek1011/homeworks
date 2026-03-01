
with open('../txt_files/words.txt', 'w', encoding='utf-8') as f:
    f.writelines('Сегодня я увидел [прилагательное] [существительное], который [глагол] [наречие]')

def replace_special_words(a,b ):
    for key, value in b.items():
        a = a.replace(f"[{key}]", value)
    return a
with open('../txt_files/words.txt', 'r', encoding='utf-8') as f:
       text = f.read()

adjective = input("Введите прилагательное: ")
noun = input("Введите существительное: ")
verb = input("Введите глагол: ")
adverb = input("Введите наречие: ")

words_dict = {"прилагательное": adjective,
              "существительное": noun,
              "глагол": verb,
              "наречие": adverb}

print(replace_special_words(text, words_dict))