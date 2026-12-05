class Book:
    def __init__(self,title,author):
        self.title = title
        self.author = author
        
book1 = Book("Python Basics", "John")
book2 = Book("Java Basics", "David")
print(book1.title)
print(book1.author)

print(book2.title)
print(book2.author)