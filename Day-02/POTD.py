# Problem of the day (15–20 min): count the payment methods in ["UPI", "Card", "UPI", "Cash", "UPI", "Card", "UPI", "Cash", "UPI"] 
# with a dict and one loop (no Counter), then find the most common with a second loop (no max). 
# Expected: {'UPI': 5, 'Card': 2, 'Cash': 2} and most common UPI 5.

payments = ["UPI", "Card", "UPI", "Cash", "UPI", "Card", "UPI", "Cash", "UPI"]

payment_count = {}

for payment in payments:
    if payment not in payment_count:
        payment_count[payment] = 1
    else:
        payment_count[payment] += 1

print(payment_count)

most_common = None
highest_count = 0

for payment, count in payment_count.items():
    if count > highest_count:
        highest_count = count
        most_common = payment

print(f"Most common: {most_common} ({highest_count})")