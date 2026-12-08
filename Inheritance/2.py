class Student:
    def get_details(self):
        self.name = "Mrugaja"
        self.rollno = 101

class Result(Student):
    def display(self):
        self.get_details()
        print("Name:", self.name)
        print("Roll No:", self.rollno)
        print("Marks: 85")

r = Result()
r.display()
