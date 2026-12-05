class Book:
    book_count = 0
    def __init__(self,title):
        self.title = title
        Book.book_count += 1
        
book1 = Book("Python Basics")
book2 = Book("Java Basics")
book3 = Book("C Basics")
print("Total Books:", Book.book_count)