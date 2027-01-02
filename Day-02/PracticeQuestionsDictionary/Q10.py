# Practice removing several keys safely, so you can strip private or 
# unneeded fields from a dict before sharing or saving it.

product = {"id": 101, "name": "Laptop", "price": 999, "stock": 50, "warehouse": "A3"}
keys_to_remove = ["stock", "warehouse"]

for key in keys_to_remove:
    product.pop(key, None)

print(product)