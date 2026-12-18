file = open("handling.txt", "w")
file.write("Hello, World!")
file.write("\nThis is a text file.")
file.close()

# file = open("handling.txt", "r")
# content = file.read()
# print(content)
# file.close()

file = open("handling.txt", "r")
print(file.readline())
print(file.readline())
file.close()


#reading all lines and returning them as list
file = open("handling.txt", "r")
lines = file.readlines()
print(lines)
file.close()

#appending to a file
file = open("handling.txt", "a")
file.write("\nI am appending to this file.")
file.close()

file = open("handling.txt", "r")
print(file.read())
file.close()


#use with statement to automatically close the file
with open("handling.txt", "r") as file:
    content = file.read()
    print(content)

#excpeption handling
try:
    with open("handling.txt", "r") as file:
        print(file.read())

except FileNotFoundError:
    print("File does not exist!")

#Practical Examples
diary = input("Enter your diary entry: ")

with open("diary.txt", "a+") as file:

    file.write(diary + "\n")

    file.seek(0)

    content = file.read()

    print("\nYour Diary:")
    print(content)



