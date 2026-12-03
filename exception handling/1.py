try:
    a = 100
    b = 0

    result = a / b
    print("Result:", result)

except ZeroDivisionError:
    print("Cannot divide by zero")

except TypeError:
    print("Invalid data type")

finally:
    print("Program completed")
