# Write small functions, then use them on the records. Later chapters
# reuse these ideas in the pipeline.
# Task 1. Write clean_dept(raw) that strips spaces, fixes the typo fiance
# → finance, and returns IT or HR in capitals and any other department in
# title case (Finance); return None for blank or missing input. Test it on
# " it ", "fiance", "" and None.

def clean_dept(raw):

    if raw is None or raw.strip() == "":
        return None

    dept = raw.strip().lower()

    if dept == "fiance":
        dept = "finance"

    if dept in ["it", "hr"]:
        return dept.upper()

    return dept.title()


for raw in [" it ", "fiance", "", None]:
    print(repr(clean_dept(raw)))

# # Task 2. Write salary_band(salary, high=40000, medium=32000) returning
# # High / Medium / Entry / Unknown, and print the band for 45000, 32000,
# # 30000 and None, plus 38000 with high=35000.

def salary_band(salary, high=40000, medium=32000):

    if salary is None:
        return "Unknown"

    if salary >= high:
        return "High"

    elif salary >= medium:
        return "Medium"

    else:
        return "Entry"


print(salary_band(45000))
print(salary_band(32000))
print(salary_band(30000))
print(salary_band(None))
print(salary_band(38000, high=35000))

# # Task 3. Sort the records [("Neha", 32000), ("Arun", 35000), ("Rahul",
# # 30000)] by salary (lowest first) with a lambda, and build a dict name →
# # annual salary with a comprehension.

people = [
    ("Neha", 32000),
    ("Arun", 35000),
    ("Rahul", 30000)
]

sorted_people = sorted(people, key=lambda x: x[1])

print(sorted_people)

salary_dict = {name: salary for name, salary in people}

print(salary_dict)