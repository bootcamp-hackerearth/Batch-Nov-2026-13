from banking import BankAccount, Circle, Rectangle, Triangle


# Bank Account
account = BankAccount("Santhosh", 5000)

account.deposit(1000)
account.withdraw(500)

print("----- Bank Account -----")
print("Account Holder:", account.account_holder)
print("Account Balance:", account.balance)

print("\nTransaction History:")
account.show_history()


# Shapes
circle = Circle(5)
rectangle = Rectangle(10, 5)
triangle = Triangle(8, 6)

print("\n----- Shape Areas -----")
print("Circle Area:", circle.area())
print("Rectangle Area:", rectangle.area())
print("Triangle Area:", triangle.area())