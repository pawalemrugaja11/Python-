try:
    a = 100
    b = 0
    operator = "/"

    if operator == "+":
        result = a + b

    elif operator == "-":
        result = a - b

    elif operator == "*":
        result = a * b

    elif operator == "/":
        result = a / b

    else:
        raise ValueError("Invalid operator")

    print("Result:", result)

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError as e:
    print("Error:", e)

finally:
    print("Calculator closed")
