

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
    def get_info(self):
        return f'Название: {self.title}, Автор: {self.author}'

book_1 = Book('Несправедливое преимущество','Роберт Кийосаки')
book_2 = Book('Законы победителей',"Бодо Шефер")
print(book_1.get_info())
print(book_2.get_info())