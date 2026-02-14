import json
import time

events = [
    {"order_id": 1, "product": "Laptop", "amount": 75000, "region": "IN"},
    {"order_id": 2, "product": "Mobile", "amount": 25000, "region": "IN"}
]

print("Publishing Events (Simulated Pub/Sub):")
for e in events:
    print("Published:", json.dumps(e))
    time.sleep(1)
