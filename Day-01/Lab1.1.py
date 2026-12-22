# Task 1. Store Priya's details in variables: name = "Priya", monthly =
# # 45000, dept = "IT". Print them on one line with print(name, dept,
# # monthly).

name = "Priya"
monthly = 45000 
dept = "IT"

print(name, monthly, dept)

# Task 2. Compute her annual salary and a 10% bonus on it. Print both.

annual = monthly * 12
bonus = float(annual * 10) /100

print(f"Annual: ${annual} Bonus: ${bonus}")

# Task 3. A CSV gives you the text "32000" and "2025-04-01". Convert the
# salary to an int, add 1500, and print the result and the type of the
# date text.

raw_salary = "32000"
raw_date = "2025-04-01"

print((int(raw_salary)+1500))
print(type(raw_date))

# Task 4. Print how many whole thousands are in 32000 and what is left
# over, using // and %.

print(32000 // 1000, 32000 % 1000)
