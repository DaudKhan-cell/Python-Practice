#Inheritance in Python
class Animal:
    def eat(self):
        print("Animal can eat")
    def sleep(self):
        print("Animal can sleep")

class Dog(Animal): #Dog class inherits from Animal class
    def bark(self):
        print("Dog can bark")

d1 = Dog()
d1.eat()
d1.sleep()
d1.bark()

