from main_math import *
from main_strings import *
from main_dicts import *
from main_lists import *

try:
    print('Math')
    print(add(14,6))
    print(substract(14,6))
    print(multiply(14,6))
    print(divide(14,6))
    print(whole(14,6))
    print(degree(2,3))
except Exception as e:
    print(e)

try:
    print('Strings')
    print(upper_case('Amanbek Zaryldykov'))
    print(lower_case('Amanbek Zaryldykov'))
    print(capitalize_('Amanbek Zaryldykov'))
    print(strip_(' Amanbek Zaryldykov '))
    print(len_('Amanbek Zaryldykov'))
    print(reserve('Amanbek Zaryldykov'))
except Exception as e:
    print(e)

try:
    fruits = ['apple', 'orange', 'peach', 'banana', 'pineapple']
    fruits_2 = ['strawberries', 'mangoes', 'grapes']

    print('Lists')
    lst = [1, 3, 2, 5, 4]
    print(sort_list(lst))
    print(find_max(lst))
    print(find_min(lst))
    print(sum_list(lst))
    print(find_element(lst, 3))
    print(unique_elements([1, 2, 2, 3, 4, 4]))
except Exception as e:
    print(e)

try:

    print('Dicts')
    d = {"a": 1, "b": 2}
    print(add_key_value(d, "c", 3))
    print(remove_key(d, "b"))
    print(merge_dicts(d, {"d": 4}))
    print(get_value_by_key(d, "c"))
    print(get_all_keys(d))
    print(get_all_values(d))


except Exception as e:
    print(e)

