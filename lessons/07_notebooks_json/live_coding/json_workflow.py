# Pasniedzējam: Atkārto funkcijas: filtrs un kategoriju kopsavilkums. Sagaidāms: food 5, 13.50 EUR, kopā 35 EUR.
import json
from pathlib import Path

def filter_expenses(expenses, category):
    result = []
    for row in expenses:
        if row["category"] == category:
            result.append(row)
    return result

def category_totals(expenses):
    totals = {}
    for row in expenses:
        category = row["category"]
        totals[category] = totals.get(category, 0.0) + row["amount_eur"]
    return totals

def main():
    with open("datasets/expenses.json", encoding="utf-8") as file:
        expenses = json.load(file)
    food = filter_expenses(expenses, "food")
    totals = category_totals(expenses)
    assert len(food) == 5
    assert round(sum(row["amount_eur"] for row in food), 2) == 13.50
    assert round(sum(totals.values()), 2) == 35.00
    output = Path("output")
    output.mkdir(exist_ok=True)
    with (output / "lesson07_totals.json").open("w", encoding="utf-8") as file:
        json.dump(totals, file, ensure_ascii=False, indent=2)
    print(totals)

if __name__ == "__main__":
    main()
