class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def details(self):
        return f"'{self.title}' by {self.author}"


if __name__ == "__main__":
    book = Book("Python 101", "Guido")
    print(book.details())
