salaries = [35000, 30000, 45000, 45000, 32000] 
print(salaries[-1:-4:-1])
print(salaries[0], salaries[-1], salaries[1:3]) 

salaries.append(38000)        
salaries.remove(30000)         
print(salaries, len(salaries)) 
print(sorted(salaries, reverse=True))   
print(sum(salaries), min(salaries), max(salaries))

salaries.insert(1,50000)

print(salaries)

print(salaries.index(50000))
print(salaries.count(45000))

salaries_copy = salaries.copy()

print(salaries_copy)

salaries.append(60000)

print(salaries_copy)