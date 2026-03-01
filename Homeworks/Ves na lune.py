

earth = float(input('Введите ваш земной вес: '))
for i in range(1,16):
     moon = earth * 0.165
     print(f' Год {i}: ваш лунный вес : {moon} кг')
     earth += 1
