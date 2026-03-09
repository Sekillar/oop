class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"{self.author} - {self.title}"

    def __repr__(self):
        return f"<Book {self.title} by {self.author}>"

book = Book("1984", "Джордж Оруэлл")
print(book)
print(repr(book))