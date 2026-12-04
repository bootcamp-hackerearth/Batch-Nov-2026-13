students_a = {101, 102, 103, 104}
students_b = {103, 104, 105, 106}


print("Common IDs:", students_a.intersection(students_b))


print("All IDs:", students_a.union(students_b))


print("Only in A:", students_a.difference(students_b))