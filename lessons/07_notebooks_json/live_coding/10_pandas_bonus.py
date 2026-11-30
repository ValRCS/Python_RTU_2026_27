import pandas as pd

df = pd.read_csv("datasets/expenses.csv")
totals = df.groupby("category")["amount_eur"].sum()
print(totals)
print(f"Kopā: {totals.sum():.2f} EUR")
