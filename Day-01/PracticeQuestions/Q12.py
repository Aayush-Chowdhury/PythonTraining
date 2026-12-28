#  Write a function to return True if the first and last number of a given list is the same. 
# If the numbers are different, return False.

numbers_x = [10, 20, 30, 40, 10]
numbers_y = [75, 65, 35, 75, 30]

len_x = len(numbers_x)
len_y = len(numbers_y)

print(numbers_x[0]==numbers_x[len_x-1])
print(numbers_y[0]==numbers_y[len_y-1])
