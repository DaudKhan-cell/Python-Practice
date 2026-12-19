class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def result(self):
        if self.marks >= 50:
            print(f"{self.name} has passed with marks: {self.marks}")
        else:
            print(f"{self.name} has failed with marks: {self.marks}")

s1 = Student("John", 75)
s1.result()
s2 = Student("Alice", 45)
s2.result()