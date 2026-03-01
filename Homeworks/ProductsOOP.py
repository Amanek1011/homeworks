
from abc import ABC, abstractmethod

class Product(ABC):
    def __init__(self, name, price):
        self._name = name
        self._price = price

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        self._price = value

    @abstractmethod
    def get_description(self):
        pass

    def get_price(self):
        return self._price

class Food(Product):
    def __init__(self, name, price, expiration_date):
        super().__init__(name, price)
        self.expiration_date = expiration_date  # Срок годности

    def get_description(self):
        return f"{self._name} - Пищевой продукт, срок годности: {self.expiration_date}"

class Electronics(Product):
    def __init__(self, name, price, warranty_period):
        super().__init__(name, price)
        self.warranty_period = warranty_period

    def get_description(self):
        return f"{self._name} - Электронный продукт, гарантия: {self.warranty_period} месяцев"

products = [Food("Бананы", 150, "2025-08-15"),
            Electronics("Наушники", 8000, 12),
            Food("Апельсины", 300, "2025-07-01"),
            Food("Кефир", 120, "2025-01-25"),
            Electronics("Ноутбук", 97000, 18),
            Electronics("Телевизор", 10000, 36)]

for product in products:
    print(f"Цена: {product.get_price()} сом, Описание: {product.get_description()}")
