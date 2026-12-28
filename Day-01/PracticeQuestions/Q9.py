# Write a program to count the total number of vowels (a, e, i, o, u) present in a given sentence.

sentence = "Learning Python is fun!"
count = 0

for i in sentence.lower():
    if i == 'a' or i == 'e' or i == 'i' or i == 'o' or i == 'u':
        count+= 1

print(count)