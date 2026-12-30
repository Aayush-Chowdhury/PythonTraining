
import csv
import json
from pathlib import Path
from datetime import datetime


# File paths
BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "data" / "employees.csv"
OUTPUT_DIR = BASE_DIR / "output" / "day05"

CLEAN_FILE = OUTPUT_DIR / "clean_employees.csv"
REJECT_FILE = OUTPUT_DIR / "rejects.csv"
SUMMARY_FILE = OUTPUT_DIR / "summary.json"


# Function 1: Read employees and assign source line numbers
def read_employees(file_path):
    employees = []

    with open(file_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for line_number, row in enumerate(reader, start=2):
            row["source_line"] = line_number
            employees.append(row)

    print(f"Records read: {len(employees)}")

    return employees


# Function 2: Remove exact duplicate records
def remove_duplicates(employees):
    seen = set()
    unique_employees = []
    duplicate_count = 0

    for employee in employees:

        # Exclude source_line because it differs between rows
        key = tuple(
            (field, value)
            for field, value in employee.items()
            if field != "source_line"
        )

        if key in seen:
            duplicate_count += 1
        else:
            seen.add(key)
            unique_employees.append(employee)

    print(f"Unique records: {len(unique_employees)}")
    print(f"Duplicates removed: {duplicate_count}")

    return unique_employees, duplicate_count


# Function 3: Validate individual employee records
def validate_employee(employee):
    reasons = []

    # Department validation
    department = employee["department"].strip().lower()

    if department not in ("", "it", "hr", "finance"):
        reasons.append(f"unknown department: {employee['department']}")

    # Salary validation
    salary = employee["salary"].strip()

    if salary != "":
        try:
            salary_value = float(salary)

            if salary_value < 0:
                reasons.append("negative salary")

        except ValueError:
            reasons.append("invalid salary")

    # Hire date validation
    hired_on = employee["hired_on"].strip()

    try:
        datetime.strptime(hired_on, "%Y-%m-%d")
    except ValueError:
        reasons.append("invalid hire date")

    return reasons


# Function 4: Separate accepted and rejected employees
def process_employees(employees):
    accepted = []
    rejected = []

    for employee in employees:
        reasons = validate_employee(employee)

        if reasons:
            rejected_employee = employee.copy()
            rejected_employee["reason"] = "; ".join(reasons)
            rejected.append(rejected_employee)
        else:
            accepted.append(employee)

    print(f"Accepted records: {len(accepted)}")
    print(f"Rejected records: {len(rejected)}")

    return accepted, rejected


# Function 5: Write records into CSV files
def write_csv(file_path, records, fieldnames):
    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(records)

    print(f"File created: {file_path.name}")


# Function 6: Write summary into JSON
def write_summary(read, duplicates, rejected, accepted):
    summary = {
        "read": read,
        "duplicates": duplicates,
        "rejected": rejected,
        "accepted": accepted
    }

    with open(SUMMARY_FILE, "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4)

    print("\nFinal Summary:")
    print(json.dumps(summary, indent=4))


# Function 7: Main function
def main():

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Step 1: Read records
    employees = read_employees(INPUT_FILE)

    # Step 2: Remove duplicates
    unique_employees, duplicate_count = remove_duplicates(employees)

    # Step 3: Validate and process
    accepted, rejected = process_employees(unique_employees)

    # Step 4: Write clean employees
    clean_fields = list(employees[0].keys()) if employees else []

    write_csv(CLEAN_FILE, accepted, clean_fields)

    # Step 5: Write rejected employees
    reject_fields = clean_fields + ["reason"]

    write_csv(REJECT_FILE, rejected, reject_fields)

    # Step 6: Write summary
    write_summary(
        read=len(employees),
        duplicates=duplicate_count,
        rejected=len(rejected),
        accepted=len(accepted)
    )

    # Step 7: Verify record reconciliation
    assert len(employees) == (
        duplicate_count + len(rejected) + len(accepted)
    )

    print("\nAll records accounted for!")


if __name__ == "__main__":
    main()
