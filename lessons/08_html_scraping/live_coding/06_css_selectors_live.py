from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[3]
html = (ROOT / "datasets/book_catalog.html").read_text(encoding="utf-8")
soup = BeautifulSoup(html, "html.parser")

# Pirms izpildes paredzi katra selektora sakritību skaitu.
for selector in ["h2", ".price", "#catalog", "article.product", "article > h2", "a[href]", ".missing"]:
    matches = soup.select(selector)
    print(selector, len(matches))
# 6, 6, 1, 6, 6, 6, 0
first = soup.select_one(".price")
print(first, first.get_text(strip=True))
print(soup.select_one(".missing"))  # None
