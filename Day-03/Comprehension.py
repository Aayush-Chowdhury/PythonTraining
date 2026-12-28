salaries = [35000, 30000, 45000, None, 45000, 32000] 
annual = [s * 12 for s in salaries if s is not None] 
print(annual) 
names = ["arun", "rahul", "priya"] 
print({n.title(): len(n) for n in names})        
print(sorted({s for s in salaries if s})) 