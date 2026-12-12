i = 1
while i <= 10:
    print(i)
    i += 1

j = 10
while j >= 1:
    print(j)
    j -= 1

myfruit = []
fruit = "apple"
while fruit != "cherry":
    myfruit.append(fruit)
    fruit = input("Enter a fruit: ")
print(myfruit)

fact = 1
number = 5
while number > 0:
    fact = fact * number
    number -= 1
print(fact)

total = 0
num = int(input("Enter a number: "))
i = 1
while i <= num:
    total = total + i
    i += 1
print(total)