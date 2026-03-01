

def salary (name = str, last_name = str,oklad = 120000, bonus = 10  ):
    a = int(input('Введите размер новогодней премии сотрудника: '))
    print('    Новогодняя премия сотрудника')
    print(f'{name} {last_name}: {a} сом')
    print(f'Оклад: {oklad}')
    print(f'Всего к выдаче: {oklad + a + (bonus * (oklad / 100 ) ) } сом')
salary('Aleksey','Alekseevich',150000,15)
salary('Boris','Dobrecov')