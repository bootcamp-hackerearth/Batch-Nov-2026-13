from book_features import Book
from bank_account import BankAccount


# Book checks
book1 = Book("Python Basics", "John", 2023)

assert book1.title == "Python Basics"
assert Book.validate_year(2024) is True
assert Book.validate_year(0) is False

book2 = Book.from_string("Java Programming,David,2022")

assert book2.author == "David"
assert book2.year == 2022

assert Book.book_count == 2

# Bank account checks
account = BankAccount("Santhosh", 5000)

account.deposit(1000)
assert account.balance == 6000

account.withdraw(2000)
assert account.balance == 4000

assert len(account.history) == 2

# Insufficient funds check
try:
    account.withdraw(10000)
    assert False, "Expected ValueError"
except ValueError as error:
    assert str(error) == "Insufficient funds"

print("All assert checks passed!")