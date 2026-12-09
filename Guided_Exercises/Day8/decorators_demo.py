
import time


# Logging Decorator
def logging_decorator(function):

    def wrapper(*args, **kwargs):
        print("Starting function:", function.__name__)

        result = function(*args, **kwargs)

        print("Function completed:", function.__name__)

        return result

    return wrapper


# Timed Decorator
def timed(function):

    def wrapper(*args, **kwargs):
        start_time = time.time()

        result = function(*args, **kwargs)

        end_time = time.time()

        print("Execution time:", end_time - start_time, "seconds")

        return result

    return wrapper


# Retry Decorator
def retry(max_attempts):

    def decorator(function):

        def wrapper(*args, **kwargs):

            attempts = 0

            while attempts < max_attempts:
                try:
                    attempts = attempts + 1

                    print("Attempt:", attempts)

                    result = function(*args, **kwargs)

                    return result

                except Exception as error:
                    print("Error:", error)

            print("All attempts failed!")

        return wrapper

    return decorator


# Sample function with all decorators
call_count = 0


@logging_decorator
@timed
@retry(max_attempts=3)
def sample_function():

    global call_count

    call_count = call_count + 1

    if call_count < 3:
        raise ValueError("Temporary error")

    print("Function executed successfully!")


# Test the function
sample_function()
