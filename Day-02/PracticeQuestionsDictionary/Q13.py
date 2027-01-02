# Write a Python program to create a new dictionary containing only a
# specified subset of keys from an existing dictionary.

user = {"id": 42, "username": "jdoe", "email": "jdoe@example.com", "password": "s3cr3t", "joined": "2021-03-15"} 
extract =  ["id", "username", "email"]

subset = {k: user[k] for k in extract}

print(subset)