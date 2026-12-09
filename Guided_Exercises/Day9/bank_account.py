
class BankAccount:

    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
        self.history = []

    def deposit(self, amount):

        if amount <= 0:
            raise ValueError("Amount must be positive")

        self.balance = self.balance + amount

        self.history.append("Deposited: " + str(amount))

        print("Amount deposited successfully!")

    def withdraw(self, amount):

        if amount <= 0:
            raise ValueError("Amount must be positive")

        if amount > self.balance:
            raise ValueError("Insufficient funds")

        self.balance = self.balance - amount

        self.history.append("Withdrawn: " + str(amount))

        print("Amount withdrawn successfully!")

    def display_balance(self):
        print("Account Holder:", self.name)
        print("Balance:", self.balance)

    def display_history(self):
        print("\nTransaction History:")

        for transaction in self.history:
            print(transaction)


# Create account
account = BankAccount("Sri", 5000)

# Deposit
account.deposit(2000)

# Withdraw
account.withdraw(1000)

# Display balance
account.display_balance()

# Display history
account.display_history()


# Assert-based checks
assert account.balance == 6000
assert len(account.history) == 2

# Test insufficient funds
try:
    account.withdraw(10000)
except ValueError as error:
    print("\nError:", error)

assert account.balance == 6000

print("\nAll tests passed!")
