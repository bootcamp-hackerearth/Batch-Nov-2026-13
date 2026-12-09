
# Two student ID lists

students_a = [101, 102, 103, 104, 105]
students_b = [104, 105, 106, 107, 108]

# Convert lists into sets
set_a = set(students_a)
set_b = set(students_b)

# Union
print("Union:", set_a.union(set_b))

# Intersection
print("Intersection:", set_a.intersection(set_b))

# Difference
print("A - B:", set_a.difference(set_b))

print("B - A:", set_b.difference(set_a))

# Symmetric Difference
print("Symmetric Difference:",
      set_a.symmetric_difference(set_b))
