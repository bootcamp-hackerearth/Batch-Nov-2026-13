
import json

students = []

while True:
    name = input("Enter student name (or stop): ")

    if name.lower() == "stop":
        break

    age = int(input("Enter student age: "))

    student = {
        "name": name,
        "age": age
    }

    students.append(student)


# Store data in JSON file
with open("students.json", "w") as file:
    json.dump(students, file, indent=4)


# Read data from JSON file
with open("students.json", "r") as file:
    saved_students = json.load(file)


print("Saved Student Details:")

for student in saved_students:
    print(student["name"], student["age"])
