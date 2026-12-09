
from collections import Counter

text = input("Enter a string: ")

result = Counter(text)

print("Character Count:")

for character, count in result.items():
    print(character, ":", count)
