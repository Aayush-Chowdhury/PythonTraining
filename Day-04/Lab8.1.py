# ======================================================================
# Lab 23.1: Read all three formats
# Training Notes - Module 1 and 2, Chapter 23
# 1. Open a terminal in the "Module 1 and 2 - Lab Files" folder (cd "C:\...\Module 1 and 2 - Lab Files") and activate .venv.
# 2. Run:  python labs/lab_23_formats.py
#    (data files are read from the data/ folder, so always run from "Module 1 and 2 - Lab Files")
# ======================================================================
# Task 1. With csv.DictReader, count the records in data/employees.csv
# whose salary is blank, and print the distinct department values exactly
# as stored: turn each into its repr text, then sort those texts.

# import csv

# with open("data/employees.csv", "r") as file:
#     reader = csv.DictReader(file)

#     blank_salary = 0
#     departments = set()

#     for row in reader:
#         if not row["salary"].strip():
#             blank_salary += 1

#         departments.add(row["department"])

# print("Blank salary count:", blank_salary)

# sorted_departments = sorted(repr(dept) for dept in departments)
# print("Departments:", sorted_departments)

# # Task 2. From data/employees.json, print each person's name and city as
# # Name (City), for people who know Python.
import json
with open("data/employees.json", encoding="utf-8") as f:
    people = json.load(f)
for p in people:
    if "Python" in p["skills"]:
        print(f"{p['name']} ({p['contact']['city']})")

# # Task 3. From the Budgets sheet of data/departments.xlsx (header in row
# # 1; columns dept_id, month, budget_inr), print the total budget_inr per
# # dept_id as a dictionary. Use load_workbook(..., data_only=True) and
# # iter_rows(values_only=True).
from openpyxl import load_workbook

workbook = load_workbook(
    "data/departments.xlsx",
    data_only=True
)

sheet = workbook["Budgets"]

rows = sheet.iter_rows(values_only=True)

header = next(rows)

totals = {}

for row in rows:
    dept_id = row[0]
    budget_inr = row[2]

    totals[dept_id] = totals.get(dept_id, 0) + budget_inr

print(totals)

workbook.close()

# # Task 4. Write the totals from Task 3 to output/budgets.json with
# # indent=2, then read the file back and print it.

import json

with open("output/budgets.json", "w") as file:
    json.dump(totals, file, indent=2)

with open("output/budgets.json", "r") as file:
    data = json.load(file)

print(data)