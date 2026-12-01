from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[3]
html = (ROOT / "datasets/book_catalog.html").read_text(encoding="utf-8")
soup = BeautifulSoup(html, "html.parser")

import csv
import json

products = []
for item in soup.select("article.product"):
    products.append({"name": item.select_one("h2").get_text(strip=True),
                     "price": float(item.select_one(".price").get_text(strip=True))})
output = ROOT / "output"
output.mkdir(exist_ok=True)
# 1. JSON saglabā skaitļu tipu.
with (output / "live_books.json").open("w", encoding="utf-8") as file:
    json.dump(products, file, ensure_ascii=False, indent=2)
with (output / "live_books.json").open(encoding="utf-8") as file:
    assert json.load(file) == products
# 2. CSV atpakaļlasīšana; visas vērtības sākotnēji str.
with (output / "live_books.csv").open("w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "price"])
    writer.writeheader()
    writer.writerows(products)
with (output / "live_books.csv").open(encoding="utf-8", newline="") as file:
    rows = list(csv.DictReader(file))
for row in rows:
    row["price"] = float(row["price"])
assert rows == products
print("Pārbaudīti:", len(rows))
