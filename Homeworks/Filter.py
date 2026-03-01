

def decorator(func):
    def wrapper(*args,**kwargs):
        if x == int or float:
            if x <= 0:
                return "Invalid input, must be positive"
        elif x == str:
            if len(x) < 3:
                return "Invalid input, must be a string with more than 3 characters"
        return func(x)
    return wrapper

@decorator
def square_number(num):
    return num ** 2

@decorator
def greet(name):
    return f"Hello, {name}!"

print(square_number(-5))
print(square_number(4))

print(greet("Joe"))
print(greet("Alice"))

