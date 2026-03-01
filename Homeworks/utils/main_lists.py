
def sort_list(x):
    return sorted(x)

def find_max(x):
    if x:
        return max(x)
    return None

def find_min(x):
    if x:
        return min(x)
    return None

def sum_list(x):
    return sum(x)

def find_element(x, element):
    try:
        return x.index(element)
    except ValueError:
        return None

def unique_elements(x):
    return list(set(x))
