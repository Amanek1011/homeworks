def add_key_value(d, key, value):
    d[key] = value
    return d

def remove_key(d, key):
    if key in d:
        del d[key]
    return d

def merge_dicts(d1, d2):
    d1.update(d2)
    return d1

def get_value_by_key(d, key):
    return d.get(key, 'Ключ не найден')

def get_all_keys(d):
    return list(d.keys())

def get_all_values(d):
    return list(d.values())
