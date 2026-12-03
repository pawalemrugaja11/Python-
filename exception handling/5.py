try:
    a = 100
    b = 10

    result = a / b

except ZeroDivisionError:
    print("Division not possible")

else:
    print("Result:", result)

finally:
    print("Execution completed")
