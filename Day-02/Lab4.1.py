# The starter file defines the same six employees as Section 4.1.
# Task 1. Print each employee as <position>. <name> using enumerate
# starting at 1.


employees = [
    {"id": 1, "name": "Arun", "dept": "IT", "salary": 35000},
    {"id": 2, "name": "Rahul", "dept": "HR", "salary": 30000},
    {"id": 3, "name": "Priya", "dept": "IT", "salary": 45000},
    {"id": 4, "name": "Anjali", "dept": "Finance", "salary": None},
    {"id": 5, "name": "Priya", "dept": "IT", "salary": 45000},
    {"id": 6, "name": "Neha", "dept": None, "salary": 32000},
]

for position,emp in enumerate(employees, start=1):
    print(position,emp['name'])

# Task 2. Count how many employees have a missing salary or department (a
# single counter).

missing_count = 0

for emp in employees:
    if emp["salary"] is None or emp["dept"] is None:
        missing_count += 1

print(missing_count)

# Task 3. Find the first employee earning more than 40000 and print their
# name; stop searching as soon as you find one.

for e in employees:
    if e['salary']>40000:
        print(e['name'])
        break

# Task 4. Build a dictionary of the highest salary per department (skip
# missing values) and print it with keys in sorted order.

highest_salary = {}

for emp in employees:
    dept = emp["dept"]
    salary = emp["salary"]

    if dept is not None and salary is not None:
        if dept not in highest_salary or salary > highest_salary[dept]:
            highest_salary[dept] = salary

for dept in sorted(highest_salary):
    print(dept, highest_salary[dept])

