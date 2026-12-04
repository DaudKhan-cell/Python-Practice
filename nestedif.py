#to check multiple conditions
# age = int(input("Enter your age: "))


# if age >= 18:
#     id_number = (input("Enter your id number: "))
#     if id_number == "1234567890":
#         print("You can enter")
#     else:
#         print("Wrong ID Number")
# else:
#     print("You are not adult, and you cannot enter")


#Assignment 
security_code = input("Enter your security code: ")
if security_code == "8899":
    department = input("Enter your department: ")
    if department == "IT":
        status = input("Enter your status: ")
        if status == "Employee":
            print("You can attend the meeting")
        else:
            print("You are not an employee")
    else:
        print("You are not in IT department")
else:
    print("Wrong security code")