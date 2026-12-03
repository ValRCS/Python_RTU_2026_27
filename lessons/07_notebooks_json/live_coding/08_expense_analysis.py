# Pasniedzējam: Izmanto iepriekšējo funkciju; 35 EUR kopā. Pārbaudi PNG; savefig pirms show.
import json
from pathlib import Path
import matplotlib.pyplot as plt
from json_workflow import category_totals

with open("datasets/expenses.json", encoding="utf-8") as file:
    expenses = json.load(file)

totals = category_totals(expenses)
assert round(sum(totals.values()), 2) == 35.00
print(f"Kopā: {sum(totals.values()):.2f} EUR")

plt.bar(list(totals), list(totals.values()))
plt.title("Izdevumi pa kategorijām")
plt.ylabel("EUR")
plt.tight_layout()
Path("output").mkdir(exist_ok=True)
plt.savefig("output/lesson07_expenses.png")
plt.show()
