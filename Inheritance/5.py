class Father:
    def father_property(self):
        print("Father: House")

class Mother:
    def mother_property(self):
        print("Mother: Gold")

class Child(Father, Mother):
    def display(self):
        print("Child inherits properties")

c = Child()
c.father_property()
c.mother_property()
c.display()
