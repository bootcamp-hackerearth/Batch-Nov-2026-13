class Money:
    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency

    def __str__(self):
        return f"{self.currency} {self.amount}"

    def __repr__(self):
        return f"Money({self.amount}, '{self.currency}')"

    def __eq__(self, other):
        return self.amount == other.amount

    def __lt__(self, other):
        return self.amount < other.amount


m1 = Money(500, "INR")
m2 = Money(200, "INR")
m3 = Money(500, "INR")

print(m1 == m3)
print(m1 < m2)

money_list = [m1, m2, m3]
print(sorted(money_list))