# Write a program that counts the total number of vowels and consonants in a given sentence, 
# ignoring spaces and special characters.

inp = "Loops are Fun!"
vow = 0
cons = 0
vowels = ['a','e','i','o','u']

for i in inp.lower():
    if i.isalpha():
        if i in vowels:
            vow+=1
        else:
            cons+=1

print(vow)
print(cons)