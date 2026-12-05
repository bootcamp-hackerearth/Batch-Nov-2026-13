class Book:
    @staticmethod
    def is_valid_year(year):
        return year > 0 and year <= 2026


print(Book.is_valid_year(2020))
print(Book.is_valid_year(-5))
print(Book.is_valid_year(2030))