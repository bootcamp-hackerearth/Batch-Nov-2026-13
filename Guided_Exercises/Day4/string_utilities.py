# String Utilities

def palindrome_check(text):
    cleaned = text.replace(" ", "").lower()

    if cleaned == cleaned[::-1]:
        print("Palindrome")
    else:
        print("Not a Palindrome")


def word_count(text):
    words = text.split()
    print("Word Count:", len(words))


def title_case(text):
    print("Title Case:", text.title())


# Main Program

text = input("Enter a string: ")

palindrome_check(text)
word_count(text)
title_case(text)