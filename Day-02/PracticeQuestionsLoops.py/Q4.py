# Write a program that accepts a number from the user and calculates the sum of all numbers 
# from 1 up to that number.

number = int(input("Enter a number"))

sum = 0
for i in range(number+1):
    sum+=i

print(sum)    
