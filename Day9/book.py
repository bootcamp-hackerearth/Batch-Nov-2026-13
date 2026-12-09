class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def display(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Year:", self.year)


book1 = Book("Python Basics", "John", 2023)
book2 = Book("Java Programming", "David", 2022)

book1.display()
print()
book2.display()