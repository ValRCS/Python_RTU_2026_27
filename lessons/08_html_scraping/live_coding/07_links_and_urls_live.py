from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[3]
html = (ROOT / "datasets/book_catalog.html").read_text(encoding="utf-8")
soup = BeautifulSoup(html, "html.parser")

from urllib.parse import urljoin

base = "https://valrcs.github.io/Python_RTU_2026_27/datasets/book_catalog.html"
for link in soup.select("a[href]"):
    href = link.get("href")
    print(href, "->", urljoin(base, href))
# Paredzi: vai / aizstāj ceļu? Vai # saglabā esošo ceļu?
for href in ["#book-1", "/index.html", "other.html", "https://example.org/"]:
    print(urljoin(base, href))
