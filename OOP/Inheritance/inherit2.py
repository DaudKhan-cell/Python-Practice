class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display(self):
        print(f"Name: {self.name}, Age: {self.age}")

class Student(Person):
    def study(self):
        print(f"{self.name} is studying.")

s1 = Student("Alice", 20)
s1.display()
s1.study()