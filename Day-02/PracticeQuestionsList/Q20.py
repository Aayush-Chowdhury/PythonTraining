# Remove all duplicate values from a list while keeping only one instance of each element.

l = [10,20,10,30,10,40,20,50,30]

l2 = list(set(l))
l2.sort()
print(l2)
