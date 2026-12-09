import time


def timed(func):
    def wrapper(*args, **kwargs):
        start = time.time()

        result = func(*args, **kwargs)

        end = time.time()

        print(f"{func.__name__} execution time: {end - start:.4f} seconds")

        return result

    return wrapper


@timed
def calculate():
    time.sleep(2)
    return "Calculation completed"


print(calculate())