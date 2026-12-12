numbers = (10, 20, 30, 40, 50, 60)

print(numbers[:3])
print(numbers[2:5])
print(numbers[::-1])

numbers = (10, 20, 10, 30, 10, 40)

print(numbers.count(10))

fruits = ("Apple", "Banana", "Mango", "Orange")

print(fruits.index("Mango"))

#length of tuple
length = len(fruits)
print(length)

numbers2 = (10, 50, 20, 80, 30)

print(max(numbers2))


print(min(numbers2))

print(sum(numbers2))

fruits = ("Apple", "Mango", "Banana")

print("Mango" in fruits)
print("Orange" in fruits)

#Examples
student = ("Daud", 22, "BSCS", 3.5)

print("Name:", student[0])
print("Age:", student[1])
print("Degree:", student[2])
print("CGPA:", student[3])

#Example2
marks = (80, 75, 90, 85, 70)

total = sum(marks)

average = total / len(marks)

print("Total Marks:", total)
print("Average Marks:", average)

#Example3
temperature = (25, 30, 28, 35, 22)

print("Highest:", max(temperature))
print("Lowest:", min(temperature))

#Example4
products = ("Milk", "Bread", "Milk", "Eggs", "Milk")

print("Milk purchased:", products.count("Milk"))
print("Bread purchased:", products.count("Bread"))

#Example5
#Important
#tuple unpacking
student = ("Ali", 22, "BSCS")

name, age, degree = student

print(name)
print(age)
print(degree)

#Example6
fruits = ["Apple", "Banana", "Mango"]

new_tuple = tuple(fruits)

print(new_tuple)

#Example7
a = (10, 20, 30)

b = (40, 50, 60)

result = a + b

print(result)