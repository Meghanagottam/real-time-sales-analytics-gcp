import time

events = [
    {"order_id": 1, "product": "Laptop", "amount": 75000},
    {"order_id": 2, "product": "Mobile", "amount": 25000}
]

print("Streaming Pipeline Output (Simulated Dataflow):")
for e in events:
    print("Processed Event:", e)
    time.sleep(1)
