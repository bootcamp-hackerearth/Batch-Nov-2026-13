
import pytest

from bank_account import BankAccount
from exceptions import InsufficientFundsError, InvalidAmountError


@pytest.fixture
def account():
    """Create a reusable bank account for testing."""
    return BankAccount("Santhosh", 1000)


def test_deposit(account):
    account.deposit(500)
    assert account.balance == 1500


def test_withdraw(account):
    account.withdraw(200)
    assert account.balance == 800


def test_insufficient_funds(account):
    with pytest.raises(InsufficientFundsError):
        account.withdraw(2000)


@pytest.mark.parametrize("amount", [0, -100, -500])
def test_invalid_deposit(account, amount):
    with pytest.raises(InvalidAmountError):
        account.deposit(amount)


@pytest.mark.parametrize("amount", [0, -100, -500])
def test_invalid_withdrawal(account, amount):
    with pytest.raises(InvalidAmountError):
        account.withdraw(amount)


def test_initial_negative_balance():
    with pytest.raises(InvalidAmountError):
        BankAccount("Test", -100)
