def raise_salary(salary, pct=5): 
    return round(salary * (1 + pct / 100), 2) 
  
def salary_range(salaries): 
    known = [s for s in salaries if s is not None] 
    return min(known), max(known) 
  
print(raise_salary(35000))                 # default pct=5 
print(raise_salary(35000, 10)) 
print(raise_salary(pct=7.5, salary=32000))  # keywords, any order 
low, high = salary_range([35000, None, 45000, 32000]) 
print(low, high)