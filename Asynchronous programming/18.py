class Student:
    def __init__(self, name):
        self.name = name

    def display_student(self):
        print("Name:", self.name)

class Sports:
    def __init__(self, sport):
        self.sport = sport

    def display_sport(self):
        print("Sport:", self.sport)

class Result(Student, Sports):
    def __init__(self, name, sport, marks):
        Student.__init__(self, name)
        Sports.__init__(self, sport)
        self.marks = marks

    def display(self):
        self.display_student()
        self.display_sport()
        print("Marks:", self.marks)

r1 = Result("Amit", "Cricket", 85)
r1.display()
