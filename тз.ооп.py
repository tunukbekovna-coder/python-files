class Book:
    def __init__(self, name, author, year,price, available):
        self.name = name
        self.author = author
        self.year = year
        self.price = price
        self.available = True

    def get_books(self):
        if not self.available:
            raise ValueError(f"Книга: {self.name} уже куплена!")
        self.available = False
        print(f"Книга: {self.name} уже куплена!")

    def return_book(self):
        self.available = True
        return (f"Книга: {self.name} вернули")

    def __str__(self):
        status = "Доступна" if self.available else "Куплена"
        return f"{self.name} - {self.author} {self.year} - {status}"
# Books = [
#    {"Война и мир", "Л.Толстой", 1945, 2000, True},
#   {"Девочка со спичками", "Волт Дисней", 1945, 2000, True},
#     {"Золушка", "Ричард Кренс", 1945, 2000, True},
#     {"Рапунцель запутанная история", "П.Чехов", 1945, 2000, True},
#     {"Красавица и чудовище", "А.Пушкин", 1945, 2000, True}
#
# ]
book1 = Book("Война и мир", "Л.Толстой", 1945, 2000, True)
book2 = Book("Девочка со спичками", "Волт Дисней", 1945, 2000, True)
book3 = Book("Золушка", "Ричард Кренс", 1945, 2000, True)
book4 = Book("Рапунцель запутанная история", "П.Чехов", 1945, 2000, True)
book5 = Book("Красавица и чудовище", "А.Пушкин", 1945, 2000, True)

class Reader:
    def __init__(self,name, reader_ticket, books):
        self.name = name
        self.reader_ticket = reader_ticket
        self.books = books


class library:
    def __init__(self, title, books, readers):
        self.title = title
        self.readers = readers
        self.books = []

books = []
while True:
    print("Добро пожаловать в магазин книг!\n ")

    print(book1)
    print(book2)
    print(book3)
    print(book4)
    print(book5)


    print("1 - взять книгу")
    print("2 - вернуть книгу")
    print("3 - добавить книгу")
    print("4 - найти книгу")
    user_input = input("Введите ваш выбор: ")

    if user_input == "1":
        name = input("название: ")
        if  name == book1.name:
            print(f"Вы купили книгу {book1.name}")
        if  name == book2.name:
            print(f"Вы купили книгу {book2.name}")
        if  name == book3.name:
            print(f"Вы купили книгу {book3.name}")
        if  name == book4.name:
            print(f"Вы купили книгу {book4.name}")
        if  name == book5.name:
            print(f"Вы купили книгу {book5.name}")

    if user_input == "2":
        name = input("название: ")
        if name == Book.name:
            print(f"Вы вернули книгу{Book.name}")

    if user_input == "3":
        name = input("название: ")
        if name == Book.name:
            print(f"Вы добавили книгу!{Book.name}")

    if user_input == "4":
        name = input("название: ")
        if name == Book.name:
            print(f"Вы нашли книгу!{Book.name}")
