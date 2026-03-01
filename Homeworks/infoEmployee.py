

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def get_details(self):
        return f'Сотрудник: {self.name}, Зарплата: {self.salary}'

class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name,salary)
        self.department = department

    def get_details(self):
        return f'Менеджер: {self.name},Отдел: {self.department},Зарплата: {self.salary}'

class Developer(Employee):
    def __init__(self, name, salary, programming_language):
        super().__init__(name,salary)
        self.programming_language = programming_language

    def get_details(self):
        return f'Разработчик: {self.name}, Язык программирования: {self.programming_language}, Зарплата: {self.salary}'

emp = Employee('Amanbek' , '70000$')
print(emp.get_details())
print("---" * 20)
mgr = Manager('Amanbek' , '70000$', 'Backend')
print(mgr.get_details())
print("---" * 20)
dvl = Developer('Amanbek' , '70000$', 'Python')
print(dvl.get_details())