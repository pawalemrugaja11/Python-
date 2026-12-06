class Student:
    def display(self):
        print("Student details")

class MCAStudent(Student):
    def display(self):
        print("MCA Student details")

obj = MCAStudent()
obj.display()
