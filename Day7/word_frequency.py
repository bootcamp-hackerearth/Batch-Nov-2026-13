from collections import Counter
import re

filename = "sample.txt"

try:
    with open(filename, "r") as file:
        text = file.read().lower()

    words = re.findall(r"\b[\w']+\b", text)

    word_count = Counter(words)

    print("Top 10 most frequent words:")

    for word, count in word_count.most_common(10):
        print(word, ":", count)

except FileNotFoundError:
    print("File not found!")