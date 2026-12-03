try:
    file = open("student.txt", "r")

    data = file.read()
    print(data)

    file.close()

except FileNotFoundError:
    print("File does not exist")

finally:
    print("File operation completed")
