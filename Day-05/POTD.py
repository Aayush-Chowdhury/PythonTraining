
prices = {
    "P01": 649.0,
    "P02": 179.0,
    "P08": 99.0
}

orders = [
    ("O1", "P01", 2),
    ("O2", "P08", 3),
    ("O3", "P99", 1),
    ("O4", "P02", 1)
]

total = 0

for order_id, product_id, quantity in orders:

    if product_id in prices:
        value = prices[product_id] * quantity

        print(f"{order_id}: {value}")

        total += value

    else:
        print(f"{order_id}: unknown product")

print(f"Total: {total}")
