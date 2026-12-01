from pathlib import Path
from math import isfinite
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[3]
soup = BeautifulSoup((ROOT / "datasets/book_catalog_incomplete.html").read_text(encoding="utf-8"), "html.parser")
# 1. Paredzi: zip rezultāts ir nepareizs, ja trūkst lauka.
print(list(zip([t.get_text(strip=True) for t in soup.select("h2")],
               [t.get_text(strip=True) for t in soup.select(".price")])))
# 2. Pārbaudi vienu ierakstu reizē.
valid = []
for item in soup.select("article.product"):
    name, price = item.select_one("h2"), item.select_one(".price")
    if name is None or price is None or not name.get_text(strip=True):
        print("Izlaists: trūkst lauka")
        continue
    try:
        amount = float(price.get_text(strip=True).removesuffix("€").strip().replace(",", "."))
        if not isfinite(amount) or amount < 0:
            raise ValueError("Nederīga cena")
    except ValueError:
        print("Izlaists: nederīga cena")
        continue
    valid.append({"name": name.get_text(strip=True), "price": amount})
print(valid)
print("Derīgi:", len(valid), "Izlaisti:", len(soup.select("article.product")) - len(valid))  # 2, 4
