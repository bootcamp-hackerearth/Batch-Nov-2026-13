
def is_palindrome(text):
    text = text.lower().replace(" ", "")
    return text == text[::-1]


def word_count(text):
    return len(text.split())


def title_case(text):
    return text.title()


sentence = input("Enter a sentence: ")

print("Palindrome:", is_palindrome(sentence))
print("Word Count:", word_count(sentence))
print("Title Case:", title_case(sentence))
