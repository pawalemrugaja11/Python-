class DuplicateError(Exception):
    pass


numbers = [10, 20, 30, 20, 40, 50]

try:
    unique = []

    for num in numbers:
        if num in unique:
            raise DuplicateError("Duplicate element found: " + str(num))

        unique.append(num)

    print("Unique Elements:", unique)

except DuplicateError as e:
    print("Error:", e)

finally:
    print("Program Completed")
