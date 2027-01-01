# Given two lists of strings, combine them index-by-index to 
# form a single list of concatenated strings.

l1 =  ["Py", "is", "awes"]
l2 =  ["thon", " ", "ome"]

for i,j in zip(l1,l2):
    print(i+j)

l3 = [i+j for i,j in zip(l1,l2) ]    

print(l3)

