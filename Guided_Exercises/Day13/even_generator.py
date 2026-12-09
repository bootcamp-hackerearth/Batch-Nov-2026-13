
def even_numbers(limit):
    number = 2

    while number <= limit:
        yield number
        number += 2


print("Even Numbers:")

for value in even_numbers(20):
    print(value)
