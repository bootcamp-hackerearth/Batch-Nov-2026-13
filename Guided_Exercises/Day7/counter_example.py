from collections import Counter

fruits = ["apple", "banana", "apple", "orange", "banana", "apple"]

result = Counter(fruits)

print("Fruit counts:", result)
print("Apple count:", result["apple"])
print("Most common fruit:", result.most_common(1))