

class Student:
    def __init__(self, name, age, grades = None):
        self.name = name
        self.age = age
        self.grades = grades
        self.grades = grades if grades is not None else []

    def add_grade(self,*args):
        self.grades.extend(args)

    def get_average_grade(self):
        if len(self.grades) == 0:
            print("no grades available to calculate the average.")
        else:
            a = sum(self.grades)
            b = len(self.grades)
            print(a / b)

    def get_grades(self):
        if len(self.grades) == 0:
            print('no ratings')
        else:
            print(self.grades)

student = Student('Amanbek', 15,[])
student.add_grade(4,2,6,4)
student.get_average_grade()
student.get_grades()



