# String Functions

name = "  AAYUSH CHOWDHURY  "
fruits = "Mango,Apple,Orange"
l = ["Mango","Apple","Orange"]

print(name.strip())
print(name.lower())
print(name.upper())
print(name.replace("AAYUSH", "GOVIND"))
print(name.startswith('A'))
print(name.endswith('T'))
print(fruits.split(","))
print(",".join(l))
print(fruits.find("Apple"))

#String Slicing

name = "AAYUSH"

print(name[0])
print(name[-1])
print(name[0:3])
print(name[2:])
print(name[:4])
print(name[::-1])

name = "Aayush"
age = 22
salary = 25000.50

print(f"My name is {name}.")
print(f"I am {age} years old.")
print(f"My salary is {salary:.2f}.")


