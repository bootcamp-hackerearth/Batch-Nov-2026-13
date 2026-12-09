class BankAccount:

    def __init__(self, account_holder, balance=0):
        if balance < 0:
            raise ValueError("Balance cannot be negative")

        self.account_holder = account_holder
        self.__balance = balance
        self.history = []

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        self.__balance += amount
        self.history.append(f"Deposited: {amount}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        if amount > self.__balance:
            raise ValueError("Insufficient funds")

        self.__balance -= amount
        self.history.append(f"Withdrawn: {amount}")

    def show_history(self):
        for transaction in self.history:
            print(transaction)