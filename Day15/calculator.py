
def calculator() -> None:
    """Perform a basic arithmetic operation."""
    try:
        first_number = float(input("Enter first number: "))
        operator = input("Enter operator (+, -, *, /): ")
        second_number = float(input("Enter second number: "))

        if operator == "+":
            result = first_number + second_number
        elif operator == "-":
            result = first_number - second_number
        elif operator == "*":
            result = first_number * second_number
        elif operator == "/":
            result = first_number / second_number
        else:
            raise ValueError("Invalid operator")

    except ValueError as error:
        print("Error:", error)
    except ZeroDivisionError:
        print("Cannot divide by zero")

    else:
        print("Result:", result)

    finally:
        print("Calculator operation completed.")
