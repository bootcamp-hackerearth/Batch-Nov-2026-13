
class BankAccount:

    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance = self.__balance + amount
            print("Amount deposited successfully!")
        else:
            print("Invalid amount!")


account = BankAccount("Sri", 5000)

print("Account Holder:", account.name)
print("Balance:", account.balance)

account.deposit(1000)

print("Updated Balance:", account.balance)

# This will raise an AttributeError
# account.balance = 10000
