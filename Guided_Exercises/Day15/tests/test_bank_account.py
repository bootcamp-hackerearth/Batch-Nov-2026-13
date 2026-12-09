import pytest
from bank_account import (
    BankAccount,
    InsufficientFundsError,
    InvalidAmountError
)


def test_deposit():
    account = BankAccount(1000)
    account.deposit(500)
    assert account.balance == 1500


def test_invalid_deposit():
    account = BankAccount(1000)

    with pytest.raises(InvalidAmountError):
        account.deposit(-100)


def test_insufficient_funds():
    account = BankAccount(1000)

    with pytest.raises(InsufficientFundsError):
        account.withdraw(2000)