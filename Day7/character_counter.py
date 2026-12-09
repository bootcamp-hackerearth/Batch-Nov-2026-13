from collections import Counter

text = input("Enter a string: ")

result = Counter(text)

print("Character frequency:")
for character, count in result.items():
    print(character, ":", count)