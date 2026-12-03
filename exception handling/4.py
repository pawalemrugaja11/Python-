student = {
    "name": "Amit",
    "marks": 85
}

try:
    print("Name:", student["name"])
    print("Age:", student["age"])

except KeyError as e:
    print("Key not found:", e)
