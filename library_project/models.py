class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        self.is_borrowed = False

    def borrow(self):
        if not self.is_borrowed:
            self.is_borrowed = True
            return f"Книгата '{self.title}' е заета."
        return f"Книгата '{self.title}' вече е заета."

    def return_book(self):
        if self.is_borrowed:
            self.is_borrowed = False
            return f"Книгата '{self.title}' е върната."
        return f"Книгата '{self.title}' не е била заета."

    def get_info(self):
        status = "Свободна" if not self.is_borrowed else "Заета"
        return f"{self.title} - {self.author} ({self.year}) | {status}"


class Library:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        return f"Добавена е книга: {book.title}"

    def remove_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                self.books.remove(book)
                return f"Премахната е книга: {title}"
        return "Книгата не е намерена."

    def list_books(self):
        if not self.books:
            return "Библиотеката е празна."
        return "\n".join([book.get_info() for book in self.books])

    def find_book(self, keyword):
        results = []
        for book in self.books:
            if keyword.lower() in book.title.lower() or keyword.lower() in book.author.lower():
                results.append(book.get_info())
        return "\n".join(results) if results else "Няма намерени резултати."

    def borrowed_books(self):
        borrowed = [b.get_info() for b in self.books if b.is_borrowed]
        return "\n".join(borrowed) if borrowed else "Няма заети книги."