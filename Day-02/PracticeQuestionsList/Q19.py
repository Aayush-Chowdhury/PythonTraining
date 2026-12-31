#  Learn to drop falsy values with filter(None, ...), a quick way to clean names, 
# form fields, or lines read from a file.

l =  ["Mike", "", "Emma", "Kelly", "", "Brad"]

l1 = [x for x in l if x!= ""]

print(l1)

print(filter(None,l)) 

# Normally, filter() expects a function as its first argument.

# But when you pass None, Python automatically checks the truthiness of each element.