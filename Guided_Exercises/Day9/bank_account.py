class BankAccount:
    def __init__(self, balance):
        self.balance = balance
        self.history = []

    def deposit(self, amount):
        self.balance += amount
        self.history.append("Deposited: " + str(amount))

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient funds")

        self.balance -= amount
        self.history.append("Withdrawn: " + str(amount))


account = BankAccount(1000)

account.deposit(500)
account.withdraw(200)

print("Balance:", account.balance)
print("History:", account.history)

try:
    account.withdraw(2000)
except ValueError as error:
    print(error)