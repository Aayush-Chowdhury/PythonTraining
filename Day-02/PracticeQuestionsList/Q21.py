# Given a list of integers, use list comprehension to create a new list that 
# contains only the even numbers from the original list.

l = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

l2 = [x for x in l if x%2==0]

print(l2)

