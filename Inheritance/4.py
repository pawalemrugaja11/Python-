class Person:
    def show_name(self):
        print("Name: Mrugaja")

class Student(Person):
    def show_rollno(self):
        print("Roll No: 101")

class Result(Student):
    def show_marks(self):
        print("Marks: 90")

r = Result()
r.show_name()
r.show_rollno()
r.show_marks()
