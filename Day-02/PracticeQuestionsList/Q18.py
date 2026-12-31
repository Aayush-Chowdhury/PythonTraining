#  Remove All Occurrences of an Item

l = [10, 20, 30, 10, 40, 10, 50]
target = 20

l.remove(20)

print(l)

new_list = [x for x in l if x!=target]
print(new_list)
