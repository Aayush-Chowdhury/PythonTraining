# Learn to pass key=stock.get to min(), so you get the key with 
# the lowest value instead of the first key alphabetically.


stock = {"apples": 34, "bananas": 12, "oranges": 57, "grapes": 8, "mangoes": 23}

lowest = min(stock, key=stock.get)

print(lowest)