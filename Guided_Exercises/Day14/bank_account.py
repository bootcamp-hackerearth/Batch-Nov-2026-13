
class InsufficientFundsError(Exception):
    pass


class InvalidAmountError(Exception):
    pass


class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise InvalidAmountError("Amount must be greater than zero")

        self.balance += amount
        print("Deposit successful")

    def withdraw(self, amount):
        if amount <= 0:
            raise InvalidAmountError("Amount must be greater than zero")

        if amount > self.balance:
            raise InsufficientFundsError("Insufficient balance")

        self.balance -= amount
        print("Withdrawal successful")


account = BankAccount(5000)

try:
    account.deposit(1000)
    account.withdraw(2000)
    print("Balance:", account.balance)

except InvalidAmountError as error:
    print("Invalid amount:", error)

except InsufficientFundsError as error:
    print("Transaction failed:", error)
