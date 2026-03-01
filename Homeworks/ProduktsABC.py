from abc import ABC, abstractmethod


class Product(ABC):

    @abstractmethod
    def get_description(self):
        pass

class Food(Product):
    def __init__(self, name, features):
        self.name = name
        self.features = features

    def get_description(self):
        return f"{self.name}: {self.features}"

class Clothing(Product):
    def __init__(self, name, features):
        self.name = name
        self.features = features

    def get_description(self):
        return f"{self.name}: {self.features}"

apple = Food("Яблоко", "Свежие, красные, 2кг")

tshirt = Clothing("Футболка", "Хлопковая, размер M")

print(apple.get_description())
print(tshirt.get_description())  