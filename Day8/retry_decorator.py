def retry(max_attempts):
    def decorator(func):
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


count = 0


@retry(max_attempts=3)
def unstable_function():
    global count
    count += 1

    if count < 3:
        raise ValueError("Temporary error")

    return "Function executed successfully"


print(unstable_function())