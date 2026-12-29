# ======================================================================
# Lab 22.1: Read a file, write a log
# Training Notes - Module 1 and 2, Chapter 22
# 1. Open a terminal in the "Module 1 and 2 - Lab Files" folder (cd "C:\...\Module 1 and 2 - Lab Files") and activate .venv.
# 2. Run:  python labs/lab_22_files.py
#    (data files are read from the data/ folder, so always run from "Module 1 and 2 - Lab Files")
# ======================================================================

# Run from the Module 1 and 2 - Lab Files folder so that data/ is found.
# Task 1. Count the data lines (excluding the header) in
# data/employees.csv and print the header line split into a list.
from pathlib import Path


file_path = Path("employees.csv") 

with open(file_path, "r", encoding="utf-8") as f:
    header = f.readline().strip().split(",")
    data_lines = f.readlines()

print("Header:", header)
print("Data lines:", len(data_lines))

# Task 2. List every file in data/ with its suffix, sorted by name.
# TODO
from pathlib import Path

data_path = Path("data")

files = sorted(data_path.iterdir(), key=lambda file: file.name)

for file in files:
    if file.is_file():
        print(file.name, "->", file.suffix)
# Task 3. Parse the hire dates "2025-01-06", "2025-03-03" and
# "2025-02-30". For each, print the weekday name, or invalid date (catch
# ValueError).

#
from datetime import datetime

dates = ["2025-01-06", "2025-03-03", "2025-02-30"]

for date in dates:
    try:
        parsed_date = datetime.strptime(date, "%Y-%m-%d")
        print(date, "->", parsed_date.strftime("%A"))

    except ValueError:
        print(date, "-> Invalid date")
# Task 4. Start a fresh log: create the output folder if needed and delete
# any old output/run.log (Path.unlink(missing_ok=True)). Then append two
# lines, start and rows=10, and print the log's contents.


from pathlib import Path

output_path = Path("output")
output_path.mkdir(parents=True, exist_ok=True)

log_file = output_path / "run.log"

log_file.unlink(missing_ok=True)

with open(log_file, "a", encoding="utf-8") as f:
    f.write("start\n")
    f.write("rows=10\n")

with open(log_file, "r", encoding="utf-8") as f:
    print(f.read())