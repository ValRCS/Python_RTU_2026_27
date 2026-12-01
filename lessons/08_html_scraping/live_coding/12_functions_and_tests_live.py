from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[3]

def extract_names(html):
    soup = BeautifulSoup(html, "html.parser")
    return [tag.get_text(strip=True) for tag in soup.select("article.product h2")]

# Tīkla pieprasījums nav funkcijas sastāvdaļa.
assert extract_names("<article class='product'><h2>A</h2></article>") == ["A"]
assert extract_names("<p>Nav preču</p>") == []
html = (ROOT / "datasets/book_catalog.html").read_text(encoding="utf-8")
assert len(extract_names(html)) == 6
print("3 pārbaudes izdevās")
# Tālāk: catalog_scraper.py un unittest.
