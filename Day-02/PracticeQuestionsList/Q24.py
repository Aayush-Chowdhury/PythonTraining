# Exercise Purpose: Practice finding a position with index() and adding an item with insert(), 
# so you can place new data exactly where it belongs.

l =  [10, 20, 30, 40, 50]
target = 30
new_item = 35

target_index = l.index(30)

l.insert(target_index+1 , new_item)

print(l)

