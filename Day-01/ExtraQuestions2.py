name = "  Anjali Kumari "
marks = "78"
attendance = "82"

# 1. Clean the student's name using strip().

print(name.strip())
# 2. Convert marks and attendance into integers.
marks = int(marks)
attendance = int(attendance)
# 3. Calculate whether the student passes or fails.
if marks>=40 and attendance>=75:
     print("Pass")
else:
     print("Fail")     
# Conditions:
# - Marks must be at least 40.
# - Attendance must be at least 75%.
# - If both conditions are satisfied, print "Passed".
# - If marks are below 40, print "Failed due to marks".
# - If attendance is below 75%, print "Failed due to attendance".