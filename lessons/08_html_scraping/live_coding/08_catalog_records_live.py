from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[3]
html = (ROOT / "datasets/book_catalog.html").read_text(encoding="utf-8")
soup = BeautifulSoup(html, "html.parser")

# 1. Viena prece: pakāpeniski atklāj tipus.
item = soup.select_one("article.product")
price_tag = item.select_one(".price")
price_text = price_tag.get_text(strip=True)
price = float(price_text)
print(price_tag, type(price_tag))
print(price_text, type(price_text))
print(price, type(price))
# 2. Visas preces; lauki viena article ietvaros.
products = []
for item in soup.select("article.product"):
    name = item.select_one("h2").get_text(strip=True)
    price = float(item.select_one(".price").get_text(strip=True))
    products.append({"name": name, "price": price})
print(products)
print(len(products), round(sum(row["price"] for row in products), 2))  # 6, 160.70
