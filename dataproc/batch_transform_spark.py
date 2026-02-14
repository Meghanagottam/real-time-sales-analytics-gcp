import pandas as pd

data = [
    {"product": "Laptop", "amount": 75000},
    {"product": "Mobile", "amount": 25000},
    {"product": "Laptop", "amount": 50000}
]

df = pd.DataFrame(data)
result = df.groupby("product")["amount"].sum().reset_index()

print("Batch Processing Output (Simulated Spark):")
print(result)
