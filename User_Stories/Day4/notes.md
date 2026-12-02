# DAY 4 – LOOPS & STRING HANDLING

## 1. Loops in Python

Loops are used to execute a block of code repeatedly.

Python has two main loops:

- for loop
- while loop

## 2. For Loop

A for loop is used to iterate over a sequence or range of values.

Example:

```python
for i in range(1, 6):
    print(i)
```

Output:

text
1
2
3
4
5

## 3. Nested Loops

A loop inside another loop is called a nested loop.

- Outer loop controls the table number.
- Inner loop performs multiplication.

Example:

```python
for i in range(1, 3):
    for j in range(1, 4):
        print(i, "x", j, "=", i * j)
```

Output:

```text
1 x 1 = 1
1 x 2 = 2
1 x 3 = 3
2 x 1 = 2
2 x 2 = 4
2 x 3 = 6
```

## 4. While Loop

A while loop executes repeatedly as long as the condition is True.

Example:

```python
i = 1

while i <= 5:
    print(i)
    i += 1
```

Output:

```text
1
2
3
4
5
```

## 5. Break Statement

The break statement is used to stop a loop immediately.

Example:

```python
for i in range(1, 6):
    if i == 3:
        break
    print(i)
```

Output:

```text
1
2
```

## 6. Random Module

The random module is used to generate random values.

Example:

```python
import random

number = random.randint(1, 100)
print(number)
```

- randint(1, 100) generates a random integer between 1 and 100.

## 7. Number Guessing Game

A number guessing game allows the user to guess a randomly generated number.

Concepts used:
- random.randint()
- while loop
- if / elif / else
- break
- attempts counter

Example:

```python
import random

secret_number = random.randint(1, 100)
attempts = 0

while True:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess == secret_number:
        print("Correct!")
        print("Total attempts:", attempts)
        break
    elif guess < secret_number:
        print("Too low!")
    else:
        print("Too high!")
```

## 8. String Handling

A string is a sequence of characters enclosed within quotes.

Example:

```python
name = "Python"
print(name)
```

## 9. String Methods

| Method | Description |
|---|---|
| lower() | Converts text to lowercase |
| upper() | Converts text to uppercase |
| title() | Converts first letter of each word to uppercase |
| split() | Splits a string into a list |
| len() | Returns the number of characters or items |

## 10. Palindrome Check

A palindrome is a word that reads the same forward and backward.

Example:

```python
word = "madam"

if word.lower() == word.lower()[::-1]:
    print("Palindrome")
else:
    print("Not a Palindrome")
```

Output:

```text
Palindrome
```

- [::-1] reverses the string.

## 11. Word Count

The split() method separates a sentence into words.
The len() function counts the words.

Example:

```python
sentence = "Python is easy to learn"

words = sentence.split()
print("Word Count:", len(words))
```

Output:

```text
Word Count: 5
```

## 12. Title Case

The title() method converts the first letter of every word to uppercase.

Example:

```python
text = "python programming language"
print(text.title())
```

Output:

```text
Python Programming Language
```

## 13. f-Strings

f-strings are used to format strings and insert variable values.

Example:

```python
name = "Notebook"
price = 50

print(f"{name} costs Rs.{price}")
```

Output:

```text
Notebook costs Rs.50
```

## 14. Formatting Alignment

| Format | Description |
|---|---|
| <15 | Left alignment |
| >10 | Right alignment |
| .2f | Displays two decimal places |

Example:

```python
price = 50

print(f"Price: {price:.2f}")
```

Output:

```text
Price: 50.00
```

## DAY 4 – PRACTICAL EXERCISES COMPLETED

1. Printed multiplication tables using nested loops.
2. Developed a number guessing game with attempt counting.
3. Implemented palindrome checking.
4. Implemented word counting.
5. Implemented title case conversion.
6. Formatted a price table using f-strings.
