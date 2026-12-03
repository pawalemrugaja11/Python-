try:
    numbers = [10, 20, 30]

    index = int("abc")
    print(numbers[index])

except ValueError:
    print("Please enter a valid integer")

except IndexError:
    print("Index out of range")
