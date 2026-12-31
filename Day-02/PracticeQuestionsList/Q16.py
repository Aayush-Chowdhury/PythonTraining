# Given a list of numbers, create a new list where each number is replaced by its square 
# (n2) using a single line of code (a list comprehension).

l = [1,2,3,4,5,6]

l2 = [x ** 2 for x in l]
print(l2)
