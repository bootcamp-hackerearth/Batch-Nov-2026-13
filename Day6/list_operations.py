# List operations
numbers = [10, 20, 30, 40, 50]

print("Original List:", numbers)

numbers.append(60)
print("After append:", numbers)

numbers.insert(1, 15)
print("After insert:", numbers)

numbers.remove(30)
print("After remove:", numbers)

numbers.pop()
print("After pop:", numbers)

print("First element:", numbers[0])
print("List length:", len(numbers))



original = [1, 2, 3]


reference = original
reference.append(4)

print("Original after reference:", original)
print("Reference:", reference)


copied = original.copy()
copied.append(5)

print("Original after copy:", original)
print("Copied list:", copied)