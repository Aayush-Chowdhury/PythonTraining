# Write a Python program to count how many times each character appears in a given string, 
# storing the results in a dictionary.

text = "hello world"

frequency = {}

for char in text:
    frequency[char] = frequency.get(char,0)+1

print(frequency)
