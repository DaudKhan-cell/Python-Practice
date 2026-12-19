class student:
    def __init__(self, name, age, cgpa):
        self.name = name
        self.age = age
        self.cgpa = cgpa
    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("CGPA:", self.cgpa)

s1 = student("John", 20, 3.5)
s1.display()
s2 = student("Alice", 22, 3.8)
s2.display()