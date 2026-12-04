f = open("demo.txt", "r")
data = f.read()

word = "Python"

if word in data:
    print("Word found")
else:
    print("Word not found")

f.close()
