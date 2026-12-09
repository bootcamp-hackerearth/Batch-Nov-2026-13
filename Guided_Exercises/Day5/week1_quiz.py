
questions = [
    ("Which function is used to display output?", "print"),
    ("Which function gets user input?", "input"),
    ("Which data type stores whole numbers?", "int"),
    ("Which data type stores decimal numbers?", "float"),
    ("Which symbol is used for comments?", "#"),
    ("Which keyword defines a function?", "def"),
    ("Which keyword is used for a condition?", "if"),
    ("Which loop runs while a condition is true?", "while"),
    ("Which loop is used to iterate over a sequence?", "for"),
    ("What is the result of 10 % 3?", "1"),
    ("Which data type stores True or False?", "bool"),
    ("Which function finds the length of a string?", "len"),
    ("Which method converts text to uppercase?", "upper"),
    ("Which keyword returns a value from a function?", "return"),
    ("Which keyword is used for global variables?", "global"),
    ("Which brackets are used for a list?", "[]"),
    ("Which operator checks equality?", "=="),
    ("What is the result of 2 ** 3?", "8"),
    ("Which keyword skips the current loop iteration?", "continue"),
    ("Which keyword stops a loop?", "break")
]

score = 0

for question, answer in questions:
    print("\n" + question)
    user_answer = input("Your answer: ")

    if user_answer.lower() == answer.lower():
        print("Correct!")
        score = score + 1
    else:
        print("Wrong! Correct answer:", answer)

print("\nQuiz Completed!")
print("Your score:", score, "/", len(questions))
