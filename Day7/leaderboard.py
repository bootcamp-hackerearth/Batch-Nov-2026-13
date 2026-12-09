from collections import namedtuple

Student = namedtuple("Student", ["name", "score"])

students = [
    Student("Arun", 85),
    Student("Bala", 92),
    Student("Kumar", 78),
    Student("Priya", 95),
    Student("Ravi", 88)
]

leaderboard = sorted(
    students,
    key=lambda student: student.score,
    reverse=True
)

print("--- Student Leaderboard ---")

for rank, student in enumerate(leaderboard, start=1):
    print(rank, student.name, student.score)