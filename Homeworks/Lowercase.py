

with open('../txt_files/text.txt', 'w') as f:
    f.writelines('My name is Amanbek, I study at the programming school CODIFY. I study Python there.')

with open ('../txt_files/text.txt', 'r') as f:
    file = f.readlines()
    upper = [i.upper()  for i in file]
    print(upper)
    lower = [i.lower() for i in file]
    print(lower)
    reserved = [i.swapcase() for i in file]
    print(reserved)


