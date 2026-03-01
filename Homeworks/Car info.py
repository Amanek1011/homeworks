

class Car:
    def __init__(self, brand, model , year):
        self.brand = brand
        self.model = model
        self.year = year
        self.info = f'{brand} {model}, {year} год'

human_1 = Car('Lexus','LX 600','2023')
print(human_1.info)
human_2 = Car('Mercedes-Benz', 'w222','2020')
print(human_2.info)
