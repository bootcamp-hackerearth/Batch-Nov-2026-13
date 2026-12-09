
# Global scope
count = 10


def global_example():
    global count
    count = 20
    print("Inside global function:", count)


def local_example():
    message = "Hello Python"
    print("Inside local function:", message)


def nonlocal_example():
    value = 10

    def inner_function():
        nonlocal value
        value = 50
        print("Inside inner function:", value)

    inner_function()
    print("Inside outer function:", value)


print("Before global function:", count)
global_example()
print("After global function:", count)

local_example()

nonlocal_example()
