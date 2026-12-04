#string indexing
text = "Hello, World!"
print(text[0])  # Output: H
print(text[-1])  # Output: !

#string slicing
print(text[0:5])

product ="Laptop Lenovo"
print(product[0:6])  # Output: Laptop

print(product[-1:-7])
print(product[-7:])  # Output: Lenovo

language = "Python Programming"
print(language[0:-1:2])

print("reverse string: ", language[::-1])  # Output: gnimmargorP nohtyP

print("reverse string: ", language[4::-1])  # Output: gmrPnhy