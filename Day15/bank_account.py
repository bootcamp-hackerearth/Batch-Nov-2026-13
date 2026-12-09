
from exceptions import InsufficientFundsError, InvalidAmountError


class BankAccount:
    """A simple bank account."""

    def __init__(self, name: str, balance: float = 0.0):
        if balance < 0:
            raise InvalidAmountError("Initial balance cannot be negative")

        self.name = name
        self.balance = balance
        self.history: list[str] = []

    def deposit(self, amount: float) -> None:
        """Add money to the account."""
        if amount <= 0:
            raise InvalidAmountError("Deposit amount must be greater than zero")

        self.balance += amount
        self.history.append(f"Deposited: {amount}")

    def withdraw(self, amount: float) -> None:
        """Withdraw money from the account."""
        if amount <= 0:
            raise InvalidAmountError("Withdrawal amount must be greater than zero")

        if amount > self.balance:
            raise InsufficientFundsError("Insufficient balance")

        self.balance -= amount
        self.history.append(f"Withdrawn: {amount}")

    def show_history(self) -> None:
        """Display transaction history."""
        if not self.history:
            print("No transactions available")
        else:
            for transaction in self.history:
                print(transaction)
