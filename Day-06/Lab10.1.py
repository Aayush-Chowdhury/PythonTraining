# Task 1. Read data/attendance.csv, print its shape and dtypes.


import pandas as pd

df = pd.read_csv("data/attendance.csv")

print("Dataset Shape:")
print(df.shape)

print("\nData Types:")
print(df.dtypes)



# Task 2. Print the summary statistics of hours, and the number of
# distinct employees.

print("\nSummary Statistics of Hours:")
print(df["hours"].describe())

print("\nNumber of Distinct Employees:")
print(df["employee_id"].nunique())


# Task 3. Show the rows where an employee worked fewer than 7 hours,
# sorted by hours.

print("\nEmployees who worked fewer than 7 hours:")

filtered_df = df.loc[df["hours"] < 7].sort_values(by="hours")

print(filtered_df)


# Task 4. Using loc, show employee_id and hours for employee 3 only; using
# iloc, show the last 2 rows of the whole table.

print("\nEmployee 3 - employee_id and hours:")

print(df.loc[df["employee_id"] == 3, ["employee_id", "hours"]])


print("\nLast 2 rows using iloc:")

print(df.iloc[-2:])
