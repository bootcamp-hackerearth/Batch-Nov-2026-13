import time
from functools import wraps


# Logging decorator
def log_function(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Completed {func.__name__}")
        return result

    return wrapper


# Timed decorator
def timed(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()

        print(f"Execution time: {end - start:.4f} seconds")
        return result

    return wrapper


# Retry decorator
def retry(max_attempts):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as error:
                    print(f"Attempt {attempt} failed: {error}")

                    if attempt == max_attempts:
                        raise

        return wrapper

    return decorator


# Closure
def multiplier(factor):
    def multiply(number):
        return number * factor

    return multiply


# Apply all decorators
attempt_count = 0


@log_function
@timed
@retry(max_attempts=3)
def sample_function():
    global attempt_count
    attempt_count += 1

    if attempt_count < 2:
        raise ValueError("Temporary failure")

    time.sleep(1)
    return "Task completed successfully"


# Test closure
double = multiplier(2)
print("Double:", double(10))

# Test decorated function
print(sample_function())