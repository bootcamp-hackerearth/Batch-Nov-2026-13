from bank_account import BankAccount

account = BankAccount(1000)

# Test deposit
account.deposit(500)
assert account.balance == 1500

# Test withdrawal
account.withdraw(200)
assert account.balance == 1300

# Test transaction history
assert len(account.history) == 2

# Test insufficient funds
try:
    account.withdraw(2000)
except ValueError:
    pass
else:
    assert False, "Expected insufficient funds error"

print("All tests passed!")