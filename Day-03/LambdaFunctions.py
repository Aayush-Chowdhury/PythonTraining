emps = [("Arun", 35000), ("Rahul", 30000), ("Priya", 45000), ("Neha", 32000)] 
print(sorted(emps, key=lambda e: e[1], reverse=True))     
print(min(emps, key=lambda e: e[1]))                      
print(sorted(emps, key=lambda e: (len(e[0]), e[0])))     