# Write a program to print the first 15 terms of the Fibonacci series. 
# The sequence starts with 0 and 1, and each subsequent number is the sum of the two preceding ones.

a = 0
b = 1

for i in range(8):
     print(a)
     sum = a+b
     a = b
     b = sum


     
