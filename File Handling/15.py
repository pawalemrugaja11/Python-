f = open("demo.txt", "r")
data = f.read()
print(data[::-1])
f.close()
