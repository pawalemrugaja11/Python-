try:
    num = 100

    try:
        result = num / 0
        print(result)

    except ZeroDivisionError:
        print("Inner Exception: Division by zero")

    numbers = [10, 20, 30]
    print(numbers[5])

except IndexError:
    print("Outer Exception: Invalid index")
