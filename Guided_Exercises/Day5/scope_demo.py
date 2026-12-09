
# Global scope
count = 10


def show_local():
    # Local variable
    name = "Sri"
    print("Local variable:", name)


def show_global():
    global count
    count = count + 5
    print("Global variable:", count)


def outer_function():
    message = "Hello"

    def inner_function():
        nonlocal message
        message = "Hello Python"

    inner_function()
    print("Nonlocal variable:", message)


show_local()
show_global()
outer_function()
