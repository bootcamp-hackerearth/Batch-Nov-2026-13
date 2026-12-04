from collections import Counter
sentence = "python is easy and python is useful"
words = sentence.split()
result = Counter(words)
print(result)