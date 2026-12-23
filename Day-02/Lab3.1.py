import statistics

# Task 1. Using the employees list in the starter, print the sorted list
# of distinct departments, skipping None (use a set; sorted cannot compare
# None with text). Hint: a set comprehension works like the list form,
# with curly braces: {e["dept"] for e in employees if e["dept"] is not
# None}.

employees = [
    {"id": 1, "name": "Arun", "dept": "IT", "salary": 35000},
    {"id": 2, "name": "Rahul", "dept": "HR", "salary": 30000},
    {"id": 3, "name": "Priya", "dept": "IT", "salary": 45000},
    {"id": 4, "name": "Anjali", "dept": "Finance", "salary": None},
    {"id": 5, "name": "Priya", "dept": "IT", "salary": 45000},
    {"id": 6, "name": "Neha", "dept": None, "salary": 32000},
]

departments = {e['dept'] for e in employees if e['dept'] is not None}

sorted_departments = sorted(departments)

print(sorted_departments)

# Task 2. Build a dictionary name_by_id mapping each id to its name and
# print the name for id 4.

dict = {e['id']:e['name'] for e in employees}
print(dict)
print(dict[4])


# Task 3. Make a list of the known salaries and print their count, total
# and average (rounded to 2 places).

known_salaries = [e['salary'] for e in employees if e['salary'] is not None]
print(f"Count: {len(known_salaries)}, Total: {sum(known_salaries)}, Average: {statistics.mean(known_salaries)}")

#  Task 4. Print the names that appear more than once, as a sorted list.
# Hint: build the list of names with a comprehension, then keep each name
# whose names.count(name) is greater than 1 (a set removes the repeats).

l = [e['name'] for e in employees]

duplicate_names = sorted({
    name for name in l if l.count(name)>1
})

print(duplicate_names)