# Task 1. Write safe_float(text) that returns a float, or None when the
# text is blank or not a number (catch only ValueError). Print it for
# "38000", " 45000.5 ", "TBD", "".
def safe_float(text):
    try:
        return float(text)
    except ValueError:
        return None


for t in ["38000", " 45000.5 ", "TBD", ""]:
    print(repr(t), safe_float(t))

# Task 2. Write check_record(rec) that raises ValueError("name is
# missing") when name is missing or blank, and ValueError(f"negative
# salary {rec['salary']}") when salary is negative. Run it on the three
# records in the starter, collecting (id, reason) for rejects; print
# accepted ids and the rejects.
records = [
    {"id": 7, "name": "Ravi", "salary": 38000},
    {"id": 8, "name": "Mira", "salary": -10},
    {"id": 9, "name": "  ", "salary": 28000},
]


def check_record(rec):
    if not rec["name"].strip():
        raise ValueError("name is missing")

    if rec["salary"] < 0:
        raise ValueError(f"negative salary {rec['salary']}")

    return rec


accepted, rejects = [], []

for rec in records:
    try:
        check_record(rec)
        accepted.append(rec["id"])

    except ValueError as err:
        rejects.append((rec["id"], str(err)))


print("accepted:", accepted)
print("rejects:", rejects)


# Task 3. Compute the average of [35000, 45000] and of an empty list
# without crashing: catch ZeroDivisionError and print no data for the
# empty case.

salary_lists = [[35000, 45000], []]

for salaries in salary_lists:
    try:
        average = sum(salaries) / len(salaries)
        print("Average:", average)

    except ZeroDivisionError:
        print("no data")

