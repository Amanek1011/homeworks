

def age_difference(dad, son):
    a = dad - (son * 2)
    print(f'{a} лет назад отцу было {dad - a } ,а сыну {son} лет')
    b = (dad - son) - son
    if b == 0:
        print ( '0' )
    else:
        print(f'Через {b} лет отцу будет {dad +b} ,а сыну {son +b}')
age_difference(36,7)