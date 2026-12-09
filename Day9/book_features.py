class Book:
    book_count = 0

    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        Book.book_count += 1

    @classmethod
    def from_string(cls, book_data):
        title, author, year = book_data.split(",")
        return cls(title, author, int(year))

    @staticmethod
    def validate_year(year):
        return 0 < year <= 2026

    def display(self):
        print(self.title, self.author, self.year)


book1 = Book("Python Basics", "John", 2023)
book2 = Book.from_string("Java Programming,David,2022")

book1.display()
book2.display()

print("Total books:", Book.book_count)
print("Valid year:", Book.validate_year(2024))
print("Invalid year:", Book.validate_year(0))