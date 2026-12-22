# Task 1. The raw record is " 7, ravi kumar , fiance , 38000 ". Split it
# on commas and strip every part. Print the list.

raw_record = " 7, ravi kumar , fiance , 38000 "
l = raw_record.split(",")
print(l)
cleaned_list = []
for x in l:
    cleaned_list.append(x.strip())
print(cleaned_list)


# Task 2 -  Turn the parts into clean values: emp_id as an int, name in
# title case, dept with the typo fixed (replace) and title case, salary as
# an int. Print them with an f-string as 7 | Ravi Kumar | Finance |
# 38,000.

emp_id = int(cleaned_list[0])
name = cleaned_list[1].title()
dept = cleaned_list[2].replace("fiance",'Finance').title()
salary = int(cleaned_list[3])

print(f"{emp_id} | {name} | {dept} | {salary}")

# Task 3. Classify the salary: print band: Medium using the same rules as
# Section 17.5 (without a function: use if / elif / else).



if salary is None: 
    print("Unknown") 
elif salary >= 40000: 
    print("High") 
elif salary >= 32000: 
    print("Medium") 
else: 
    print("Entry")

# Task 4. Print True if the email ravi.kumar@example.com has exactly one @
# and ends with .com, otherwise False.
email = "ravi.kumar@exaample.com"

count = 0

for i in email:
    if i=='@':
        count+=1

if count==1 and email.endswith(".com"):
    print("True")
else:
    print("False")    
