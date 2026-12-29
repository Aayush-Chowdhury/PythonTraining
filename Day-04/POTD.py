import csv

def repeated(ids):
    seen = set()
    duplicates = []

    for id in ids:
        if id in seen:
            if id not in duplicates:
                duplicates.append(id)
        else:
            seen.add(id)

    return duplicates, len(seen)


ids = ["O1", "O2", "O3", "O2", "O4", "O1", "O2"]

print(repeated(ids))



employee_ids = []

with open("data/employees.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        employee_ids.append(row["employee_id"])

print(repeated(employee_ids))