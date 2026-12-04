# Original list
a = [10, 20, 30]

# Reference
b = a
b.append(40)

print("Original list:", a)
print("Reference list:", b)

# Copy
c = a.copy()
c.append(50)

print("Original list:", a)
print("Copied list:", c)