from collections import defaultdict

students = defaultdict(list)

students["Python"].append("Arun")
students["Python"].append("Priya")
students["Java"].append("Kumar")

print("Student groups:", dict(students))
print("Python students:", students["Python"])
print("C students:", students["C"])