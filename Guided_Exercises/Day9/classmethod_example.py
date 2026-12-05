class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    @classmethod
    def from_string(cls, details):
        title, author = details.split(",")
        return cls(title, author)


book1 = Book.from_string("Python Basics,John")

print(book1.title)
print(book1.author)