from exceptions import InsufficientFundsError, InvalidAmountError


class BankAccount:

    def __init__(self, name: str, balance: float = 0.0) -> None:
        if balance < 0:
            raise InvalidAmountError("Initial balance cannot be negative")

        self.name: str = name
        self.balance: float = balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise InvalidAmountError("Deposit amount must be positive")

        self.balance += amount

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise InvalidAmountError("Withdrawal amount must be positive")

        if amount > self.balance:
            raise InsufficientFundsError("Insufficient balance")

        self.balance -= amount

    def display_balance(self) -> None:
        print("Account Holder:", self.name)
        print("Balance:", self.balance)