
# List operations

numbers = [10, 20, 30, 40, 50]

print("Original List:", numbers)

# Add an element
numbers.append(60)
print("After append:", numbers)

# Insert an element
numbers.insert(1, 15)
print("After insert:", numbers)

# Remove an element
numbers.remove(30)
print("After remove:", numbers)

# Access an element
print("First element:", numbers[0])

# Slice the list
print("First three elements:", numbers[0:3])

# Copy vs Reference

original = [10, 20, 30]

# Reference
reference = original

# Copy
copied = original.copy()

original.append(40)

print("\nOriginal:", original)
print("Reference:", reference)
print("Copied:", copied)
