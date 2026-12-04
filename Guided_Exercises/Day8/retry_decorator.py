def retry(max_attempts):
    def decorator(func):
        def wrapper():
            for attempt in range(max_attempts):
                try:
                    return func()
                except Exception:
                    print("Retrying...")

            print("All attempts failed")

        return wrapper
    return decorator


count = 0

@retry(3)
def test_function():
    global count
    count += 1

    if count < 3:
        raise ValueError("Something went wrong")

    print("Success!")


test_function()