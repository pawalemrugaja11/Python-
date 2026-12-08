class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

class MeritStudent(Student):
    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)

        if self.marks >= 90:
            print("Grade: A+")
            print("Distinction")
        elif self.marks >= 75:
            print("Grade: A")
        elif self.marks >= 60:
            print("Grade: B")
        else:
            print("Grade: C")

m = MeritStudent("Mrugaja", 95)
m.display()
