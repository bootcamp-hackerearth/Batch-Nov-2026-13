import time
def timed(func):
    def wrapper():
        start = time.time()
        func()
        end = time.time()
        print("Execution time:", end - start, "seconds")
    return wrapper
@timed
def greet():
    print("Hello Python!")
    time.sleep(1)
greet()