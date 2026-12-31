# Given a list, extract a “slice” containing the middle three elements.

l = [1,2,3,4,5,6,7,8,9]

middle = int(len(l)/2)

print(l[middle-1:middle+2])