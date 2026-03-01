

words = ["apple", "sky", "grape", "kiwi", "orange", "straw", "tomato",
         "carrot", "lettuce", "plane", "pizza", "cloud", "pasta", "cake", "water"]

glas = set('aeiou')

def glas_v_bukve(word):
    return any(i in glas for i in word)

print(list(filter(glas_v_bukve, words)))










# def glas_bukv(*args, **kwargs):
#     a = []
#     for i in words:
#         if ['a', 'e', 'i', 'o', 'u'] in i:
#             a.append(i)

