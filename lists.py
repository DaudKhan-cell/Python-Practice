data = ["Daud", 22, 3.65, True]

print(data)

#fruits = ["Apple", "Banana", "Mango", "Orange"]

#print(fruits[0])
#print(fruits[1])
#print(fruits[2])
#print(fruits[3])

#slicing
numbers = [10, 20, 30, 40, 50]

print(numbers[1:4])

print(numbers[:3])   # [10, 20, 30]
print(numbers[2:])   # [30, 40, 50]
print(numbers[:])    # Complete list

fruits = ["Apple", "Banana"]

fruits.append("Mango")

print(fruits)

fruits.insert(1, "Cherry")

print(fruits)

list1 = [10, 20, 30]
list2 = [40, 50]

list2.extend(list1)

print(list2)


fruits = ["Apple", "Banana", "Mango"]

fruits.remove("Banana")

print(fruits)


myList3 = [10, 20, 30, 40, 50]
print(myList3.pop())  # Output: 30


numbers = [50, 10, 40, 20, 30]

numbers.sort()

print(numbers)

numbers.sort(reverse=True)

print(numbers)

numbers.reverse() #does not sort, it just reverses the list existing order

print(numbers)


print(fruits.index("Mango"))

myList4 = [10, 10, 20, 30, 40, 50]
print(myList4.count(10))  # Output: 2


numbers = [10, 20, 30]

numbers.clear()

print(numbers)

original = [10, 20, 30]

new_list = original.copy()

print(new_list)

marks = [65, 78, 90, 55, 85]

# Display all marks
print("All Marks:", marks)

# Add a new student's marks
marks.append(95)

# Sort marks
marks.sort()

# Find highest marks
print("Highest Marks:", max(marks))

# Find lowest marks
print("Lowest Marks:", min(marks))

# Calculate average
average = sum(marks) / len(marks)

print("Average Marks:", average)

cart = []

# Add products
cart.append("Laptop")
cart.append("Mouse")
cart.append("Keyboard")

print("Shopping Cart:", cart)

# Remove a product
cart.remove("Mouse")

print("Updated Cart:", cart)

# Add another product
cart.append("Headphones")

print("Final Cart:", cart)


students = ["Ali", "Ahmad", "Usman", "Daud"]

name = input("Enter student name: ")

if name in students:
    print("Student Found!")

else:
    print("Student Not Found!")


numbers = [15, 45, 10, 90, 25]

largest = numbers[0]

for num in numbers:

    if num > largest:
        largest = num

print("Largest Number:", largest)