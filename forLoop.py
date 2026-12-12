for i in range(10):
    print(i)

for i in range(0, 10, 2):
    print(i)

fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

for fruit in fruits:
    myfruit = []
    if fruit == "cherry":
        myfruit.append(fruit)
        print(myfruit)
    
characters = "Hello"
for character in characters:
    print(character)

fact = 1
number = 5
for i in range(1, number + 1):
    fact = fact * i
print(fact)




