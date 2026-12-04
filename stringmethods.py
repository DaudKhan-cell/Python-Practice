#string methods

text1 = "    Hello Python Learner"
'remove extra spaces from the string'
print(text1.strip())  # Output: Hello Python Learner

#to convert the string to uppercase
print(text1.upper().strip())  

#to proper case the string
print(text1.title().strip()) 

#to lower case the string
print(text1.lower().strip())

#replace python word

print(text1.replace("Python", "Java").strip())  # Output: Hello Java Learner

#count the number of occurrences of a substring in the string
print(text1.count("Python"))  # Output: 1

print(text1.count("o"))  # Output: 2

print(text1.strip().startswith("Hello"))  # Output: True

#check if only numbers are present

dummyNumber = "1234567890"
print(dummyNumber.isnumeric())  # Output: True

msg = "Welcome to Python Programming"

#split the string into a list of words
words = msg.split()
print(words)  # Output: ['Welcome', 'to', 'Python', 'Programming']

joined_words = " ".join(words)
print(joined_words)  # Output: Welcome to Python Programming

email = "john.doe@example.com"
print("Position of Domain in email is:", email.find("@")+1)

