
class InsufficientFundsError(Exception):
    """Raised when the withdrawal amount exceeds the balance."""
    pass


class InvalidAmountError(Exception):
    """Raised when the amount is zero or negative."""
    pass
