def calculator() -> None:
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        operator = input("Enter operator (+, -, *, /): ")

        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            result = num1 / num2
        else:
            raise ValueError("Invalid operator")

    except ValueError as error:
        print("Error:", error)

    except ZeroDivisionError:
        print("Cannot divide by zero!")

    else:
        print("Result:", result)

    finally:
        print("Calculator execution completed.")


if __name__ == "__main__":
    calculator()