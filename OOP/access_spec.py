class Student:
    def __init__(self):
        self.name = "Daud Khan" #public attribute

s1 = Student()
print(s1.name) #accessing public attribute

class Marks:
    def __init__(self):
        self.__marks = 75 #private attribute
    def get_marks(self):
        return self.__marks #accessing private attribute through getter method

m1 = Marks()
print(m1.get_marks()) #accessing private attribute through getter method

class Family:
    def __init__(self):
        self._fathername = "John" #protected attribute

f1 = Family()
print(f1._fathername) #accessing protected attribute


#protected in python can be accessed from anywhere but it is not recommended to access it outside the class or its subclasses.
