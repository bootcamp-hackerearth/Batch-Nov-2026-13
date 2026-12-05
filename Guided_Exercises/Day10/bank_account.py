class BankAccount:
    def __init__(self, balance):
        self._balance = balance
        self.history = []

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        self._balance += amount
        self.history.append("Deposited: " + str(amount))

    def withdraw(self, amount):
        if amount > self._balance:
            raise ValueError("Insufficient funds")

        self._balance -= amount
        self.history.append("Withdrawn: " + str(amount))


account = BankAccount(1000)

account.deposit(500)

print("Balance:", account.balance)
