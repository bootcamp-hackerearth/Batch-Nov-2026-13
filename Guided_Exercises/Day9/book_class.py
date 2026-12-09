
class Book:

    # Class attribute
    book_count = 0

    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

        Book.book_count = Book.book_count + 1

    # Class method
    @classmethod
    def from_string(cls, book_details):
        title, author, year = book_details.split(",")
        return cls(title, author, int(year))

    # Static method
    @staticmethod
    def is_valid_year(year):
        if year > 0 and year <= 2026:
            return True
        else:
            return False

    def display(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Year:", self.year)


# Creating objects
book1 = Book("Python Basics", "John", 2020)
book2 = Book("Java Programming", "David", 2022)

book3 = Book.from_string("Data Science, Smith, 2023")

book1.display()
print()

book2.display()
print()

book3.display()

print("\nTotal Books:", Book.book_count)

print("Is 2024 valid?", Book.is_valid_year(2024))
print("Is 2030 valid?", Book.is_valid_year(2030))
