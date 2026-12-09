
from collections import namedtuple

Student = namedtuple("Student", ["name", "score"])

students = [
    Student("Arun", 85),
    Student("Priya", 95),
    Student("Kumar", 75),
    Student("Divya", 90),
    Student("Ravi", 80)
]

# Sort students by score in descending order
leaderboard = sorted(
    students,
    key=lambda student: student.score,
    reverse=True
)

print("STUDENT LEADERBOARD")

rank = 1

for student in leaderboard:
    print(rank, student.name, "-", student.score)
    rank = rank + 1
