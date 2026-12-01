from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
html = '<article class="product"><h2>Python pamati</h2><p class="price">25.90</p></article>'
# 1. Paredzi tipu un garumu.
print(type(html), len(html))
# 2. HTML fails ir tāds pats teksts, tikai garāks.
html = (ROOT / "datasets/book_catalog.html").read_text(encoding="utf-8")
print(html[:250])
# 3. Atver to pašu failu pārlūkā; salīdzini ar View Source.
