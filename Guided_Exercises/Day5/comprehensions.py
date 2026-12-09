
# 1. Print numbers from 1 to 10
numbers = [x for x in range(1, 11)]
print("1.", numbers)

# 2. Print even numbers
even_numbers = [x for x in range(1, 21) if x % 2 == 0]
print("2.", even_numbers)

# 3. Print odd numbers
odd_numbers = [x for x in range(1, 21) if x % 2 != 0]
print("3.", odd_numbers)

# 4. Find squares of numbers
squares = [x * x for x in range(1, 6)]
print("4.", squares)

# 5. Find cubes of numbers
cubes = [x * x * x for x in range(1, 6)]
print("5.", cubes)

# 6. Convert names to uppercase
names = ["sri", "abi", "ram"]
upper_names = [name.upper() for name in names]
print("6.", upper_names)

# 7. Find numbers greater than 5
values = [2, 5, 8, 10, 3, 7]
greater_numbers = [x for x in values if x > 5]
print("7.", greater_numbers)

# 8. Find length of each word
words = ["apple", "banana", "cat"]
lengths = [len(word) for word in words]
print("8.", lengths)

# 9. Convert negative numbers to positive
values = [-2, -5, 3, -8, 4]
positive_numbers = [abs(x) for x in values]
print("9.", positive_numbers)

# 10. Find multiples of 3
multiples = [x for x in range(1, 31) if x % 3 == 0]
print("10.", multiples)
