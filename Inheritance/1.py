class Person:
    def display_person(self):
        print("Name: Mrugaja")
        print("Age: 21")

class Student(Person):
    def display_student(self):
        print("Course: MCA")
        print("College: IMCC")

s = Student()
s.display_person()
s.display_student()
