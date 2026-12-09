
def add(num1: int, num2: int) -> int:
    return num1 + num2


def calculate_average(marks: list[int]) -> float:
    total: int = sum(marks)
    average: float = total / len(marks)
    return average


def display_student(name: str, age: int) -> None:
    print("Name:", name)
    print("Age:", age)


result: int = add(10, 20)
print("Addition:", result)

marks: list[int] = [80, 90, 85]
print("Average:", calculate_average(marks))

display_student("Arun", 21)
