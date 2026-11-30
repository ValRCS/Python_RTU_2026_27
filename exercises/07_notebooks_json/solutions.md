# 7. nodarbības pamatuzdevumu atsauces risinājumi

Vispirms mēģini patstāvīgi. 7.3 kodu sadali atsevišķās notebook šūnās. Colab 7.4 vari turpināt 09_json_files_and_analysis.ipynb, izmantojot jau ielādētos datus.

## 7.1. Personīgā grāmatu kolekcija

```python
import json
from pathlib import Path
books = [
    {"title": "Mazais princis", "author": "A. de Sent-Ekziperī", "year": 1943, "read": True},
    {"title": "Hobits", "author": "Dž. R. R. Tolkīns", "year": 1937, "read": False},
    {"title": "Mērnieku laiki", "author": "Kaudzītes", "year": 1879, "read": True},
]
Path("output").mkdir(exist_ok=True)
with open("output/books.json", "w", encoding="utf-8") as file:
    json.dump(books, file, ensure_ascii=False, indent=2)
with open("output/books.json", encoding="utf-8") as file:
    restored = json.load(file)
assert restored == books
print(len(restored))
```

Sagaidāmais: 3 ieraksti; atjaunotais saraksts sakrīt ar sākotnējo.

## 7.2. Izdevumi virs 3 EUR

```python
import json
from pathlib import Path
with open("datasets/expenses.json", encoding="utf-8") as file:
    expenses = json.load(file)
selected = []
for row in expenses:
    if row["amount_eur"] > 3:
        selected.append(row)
Path("output").mkdir(exist_ok=True)
with open("output/large_expenses.json", "w", encoding="utf-8") as file:
    json.dump(selected, file, ensure_ascii=False, indent=2)
amount = sum(row["amount_eur"] for row in selected)
print(len(selected), f"{amount:.2f} EUR")
assert len(selected) == 4
assert round(amount, 2) == 22.90
```

Sagaidāmais: 4 ieraksti; 22.90 EUR.

## 7.3. Mana pirmā analīzes piezīmju grāmata

```python
# 1. koda šūna
numbers = [2, 4, 6, 8, 10]
# 2. koda šūna
print(min(numbers))
# 3. koda šūna
print(max(numbers))
# 4. koda šūna
print(sum(numbers) / len(numbers))
```

Sagaidāmais: 2, 10, 6.0.

## 7.4. Sakārtota izdevumu diagramma

```python
import json
from pathlib import Path
import matplotlib.pyplot as plt
with open("datasets/expenses.json", encoding="utf-8") as file:
    expenses = json.load(file)
totals = {}
for row in expenses:
    category = row["category"]
    totals[category] = totals.get(category, 0.0) + row["amount_eur"]
categories = sorted(totals, key=totals.get)
print(categories)
print(f"Kopā: {sum(totals.values()):.2f} EUR")
assert round(sum(totals.values()), 2) == 35.00
Path("output").mkdir(exist_ok=True)
plt.barh(categories, [totals[c] for c in categories])
plt.xlabel("EUR")
plt.title("Izdevumi pa kategorijām")
plt.tight_layout()
plt.savefig("output/sorted_expenses.png")
plt.show()
```

Sagaidāmais: household, transport, food, books; 35.00 EUR; PNG fails.
