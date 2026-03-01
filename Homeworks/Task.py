from datetime import datetime

class Task:
    def __init__(self, task_name, description, deadline):
        self.task_name = task_name
        self.description = description
        self.deadline = datetime.strptime(deadline, "%Y-%m-%d")

    def days_left(self):
        current_date = datetime.now()
        delta = self.deadline - current_date
        return delta.days

    @classmethod
    def from_string(cls, task_string):
        task_name, deadline = task_string.split(',')
        return cls(task_name.strip(), "Описание не указано", deadline.strip())

task_string = "Купить хлеб,2025-01-27"
task = Task.from_string(task_string)

print(f"Задача: {task.task_name}")
print(f"Описание: {task.description}")
print(f"Дней до дедлайна: {task.days_left()} дней")
