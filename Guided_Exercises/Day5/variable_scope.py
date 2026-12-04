# Global variable
message = "I am a global variable"


def show_message():
    # Local variable
    name = "Python Student"

    print("Inside function:")
    print(message)
    print(name)


show_message()

print("Outside function:")
print(message)

