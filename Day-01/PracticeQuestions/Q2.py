# Iterate through the first 10 numbers (0–9). In each iteration, print the current number, 
# the previous number, and their sum.

for i in range(0, 10):
    previous = i - 1
    total = i + previous

    print(i, previous, total)