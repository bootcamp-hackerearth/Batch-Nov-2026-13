
from collections import Counter

file = open("Guided_Exercises/Day7/sample_text.txt", "r")

text = file.read()

file.close()

# Convert text into lowercase
text = text.lower()

# Remove punctuation
text = text.replace(".", "")
text = text.replace(",", "")

# Split text into words
words = text.split()

# Count words
word_count = Counter(words)

# Display top 10 words
print("Top 10 Most Frequent Words:")

for word, count in word_count.most_common(10):
    print(word, ":", count)
