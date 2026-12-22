employee_name = "  RAHUL SHARMA  "
basic_salary = "35000"
bonus_percentage = "12.5"

# 1. Remove extra spaces from the employee name.

print(employee_name.strip())
# 2. Convert the name to lowercase.
print(employee_name.lower())
# 3. Convert basic_salary into an integer.
print(type(int(basic_salary)))
# 4. Convert bonus_percentage into a float.
print(type(float(bonus_percentage)))
# 5. Calculate the bonus amount.
bonus_amount = float(float(basic_salary) * 12.5)/100
print(bonus_amount)
# 6. Calculate the total salary.
total_salary = bonus_amount + float(basic_salary)
print(total_salary)
# 7. Print the employee details using an f-string.
print(f"Name: {employee_name} | Salary : {basic_salary} | Bonus: {bonus_amount}")