age = 15

try:
    if age < 18:
        raise ValueError("Age must be 18 or above")

    print("Eligible for voting")

except ValueError as e:
    print("Error:", e)
