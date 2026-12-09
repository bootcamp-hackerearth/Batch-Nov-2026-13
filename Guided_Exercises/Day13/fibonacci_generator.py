
from itertools import islice


def fibonacci():
    first = 0
    second = 1

    while True:
        yield first

        next_number = first + second
        first = second
        second = next_number


print("First 10 Fibonacci Numbers:")

for number in islice(fibonacci(), 10):
    print(number)

