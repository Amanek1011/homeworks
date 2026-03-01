from abc import ABC, abstractmethod

class Menuitem(ABC):
    @abstractmethod
    def get_price(self):
        pass

class MainDish(Menuitem):
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def get_price(self):
        return f"{self.name} (основное блюдо): {self.price} сом"


class Dessert(Menuitem):
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def get_price(self):
        return f"{self.name} (десерт): {self.price} сом"

menu_items = [MainDish("Стейк", 1200),
              MainDish("Паста", 800),
              Dessert("Тирамису", 500),
              Dessert("Чизкейк", 450)]

for item in menu_items:
    print(item.get_price())