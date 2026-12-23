emp = {"employee_id": 4, "name": "Anjali", "dept_id": 30, "salary": None} 
print(emp["name"]) 
print(emp.get("email"))                  
print(emp.get("email", "not on file"))   
emp["salary"] = 41000.0                  
emp["city"] = "Kochi"                 
for key, value in emp.items(): 
    print(key, "=", value)

employee = {
    "id": 101,
    "name": "Ravi",
    "department": "IT",
    "salary": 45000
}

print(employee["name"])
print(employee["salary"])

print(employee.get("name"))
print(employee.get("age"))
print(employee.get("age", 22))

print(employee.keys())

print(employee.values())

print(employee.items())

employee.update({
    "salary": 50000,
    "age": 22
})

print(employee)