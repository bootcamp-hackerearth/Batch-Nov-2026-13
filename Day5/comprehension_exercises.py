numbers = [x for x in range(1, 11)]
print("1.", numbers)



even_numbers = [x for x in range(1, 21) if x % 2 == 0]
print("2.", even_numbers)


squares = [x ** 2 for x in range(1, 11)]
print("3.", squares)


odd_numbers = [x for x in range(1, 21) if x % 2 != 0]
print("4.", odd_numbers)


names = ["santhosh", "arun", "kumar"]
uppercase_names = [name.upper() for name in names]
print("5.", uppercase_names)


words = ["apple", "cat", "banana", "dog", "orange"]
long_words = [word for word in words if len(word) > 4]
print("6.", long_words)


numbers = [1, 2, 3, 4, 5]
result = [x * 5 for x in numbers]
print("7.", result)


celsius = [0, 10, 20, 30, 40]
fahrenheit = [(c * 9/5) + 32 for c in celsius]
print("8.", fahrenheit)


numbers = [-5, 10, -2, 8, 0, 15]
positive_numbers = [x for x in numbers if x > 0]
print("9.", positive_numbers)


squares_dict = {x: x ** 2 for x in range(1, 6)}
print("10.", squares_dict)
