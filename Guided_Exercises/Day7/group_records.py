
from collections import defaultdict

students = [
    ("Arun", "CSE"),
    ("Priya", "ECE"),
    ("Kumar", "CSE"),
    ("Divya", "IT"),
    ("Ravi", "ECE"),
    ("Meena", "IT")
]

departments = defaultdict(list)

for name, department in students:
    departments[department].append(name)

print("Students Grouped by Department:")

for department, names in departments.items():
    print(department, ":", names)
