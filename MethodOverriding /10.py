class Student:
    def grade(self):
        print("Normal Student")

class MeritStudent(Student):
    def grade(self):
        marks = 95

        if marks >= 90:
            print("Distinction")
        else:
            print("Normal Grade")

obj = MeritStudent()
obj.grade()
