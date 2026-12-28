# Write a Python program to determine how many elements are in a set without using 
# the built-in len() function.

s = {10,20,30,40}
count = 0

for i in s:
    count+=1

print(count)    
