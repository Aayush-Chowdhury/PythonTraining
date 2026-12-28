def total(*amounts): 
  return sum(amounts) 


def describe(name, **details): 
  extras = ", ".join(f"{k}={v}" for k, v in details.items()) 
  return f"{name} ({extras})" 


print(total(35000, 30000, 45000)) 
print(describe("Arun", dept="IT", city="Kochi"))

raw = [" it ", "HR", " finance"] 
print(list(map(str.strip, raw))) 
print(list(filter(lambda s: s > 31000, [35000, 30000, 45000, 32000]))) 
print([s for s in [35000, 30000, 45000, 32000] if s > 31000]) 

