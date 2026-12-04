# 1. palindrome
word = input("Enter a word: ")
if word.lower() == word[::-1].lower():
    print("It is a palindrome.")
else:
    print("It is not a palindrome.")


# 2.Count the words in a sentence
sentence = input("\nEnter a sentence: ")
words = sentence.split()
print("Total number of words:", len(words))

# 3. Convert a sentence into title case
text = input("\nEnter a sentence to convert: ")
print("Title Case:", text.title())
