# Write a Python program to generate a dictionary of the squares of numbers from 1 to 10 using a dictionary 
# comprehension in a single line.

squares = {i: i**2 for i in range(1,11)}

print(squares)