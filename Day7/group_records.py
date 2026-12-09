from collections import defaultdict

students = [
    {"name": "Arun", "department": "ECE"},
    {"name": "Bala", "department": "CSE"},
    {"name": "Kumar", "department": "ECE"},
    {"name": "Ravi", "department": "IT"},
    {"name": "Priya", "department": "CSE"}
]

groups = defaultdict(list)

for student in students:
    groups[student["department"]].append(student["name"])

for department, names in groups.items():
    print(department, ":", names)