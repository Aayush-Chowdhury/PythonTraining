# Write a Python program to retrieve a specific value 
# from a dictionary that is nested inside another dictionary.

person = {"name": "Carol", "address": {"city": "Paris", "zip": "75001"}}

print(person['address']['zip'])

student = {"name": "Dave", "grades": {"math": 88, "science": 92, "history": 75}}

his_marks = student.get("grades",{}).get("history")

print(his_marks)