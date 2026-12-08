class College:
    def __init__(self):
        self.college = "IMCC"

class Department(College):
    def __init__(self):
        super().__init__()
        self.department = "MCA"

    def display(self):
        print("College:", self.college)
        print("Department:", self.department)

d = Department()
d.display()
