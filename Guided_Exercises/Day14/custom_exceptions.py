class InsufficientFundsError(Exception):
    pass


class InvalidAmountError(Exception):
    pass


def withdraw(balance, amount):
    if amount <= 0:
        raise InvalidAmountError("Amount must be greater than zero.")

    if amount > balance:
        raise InsufficientFundsError("Insufficient balance.")

    return balance - amount


try:
    new_balance = withdraw(5000, 6000)
    print("Remaining balance:", new_balance)

except InvalidAmountError as error:
    print("Invalid amount:", error)

except InsufficientFundsError as error:
    print("Withdrawal failed:", error)