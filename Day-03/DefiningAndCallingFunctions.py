def clean_name(raw): 
    return raw.strip().title() 
  
for raw in ["  priya nair ", "ARUN", "neha"]: 
    print(repr(clean_name(raw))) 