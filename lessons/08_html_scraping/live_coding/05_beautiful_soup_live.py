from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[3]
html = (ROOT / "datasets/book_catalog.html").read_text(encoding="utf-8")
soup = BeautifulSoup(html, "html.parser")

# 1. Salīdzini str, BeautifulSoup un Tag.
print(type(html), type(soup))
heading = soup.find("h1")
print(heading, type(heading))
print(heading.get_text(strip=True))
# 2. Viens elements pret kolekciju.
headings = soup.find_all("h2")
print(len(headings))  # 6
for tag in headings:
    print(tag.get_text(strip=True))
# 3. Paredzi atšķirību.
print(soup.find("h6"), soup.find_all("h6"))
