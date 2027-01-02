# Write a Python program to find the key associated with 
# the highest numerical value in a dictionary.

scores = {"Alice": 88, "Bob": 95, "Carol": 72, "Dave": 95, "Eve": 84}

max_score = max(scores, key = scores.get)

print(max_score)

best_score = max(scores.values())

l = [k for k,v in scores.items() if v == best_score ]

print(l)

