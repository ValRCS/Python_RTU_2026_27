from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[3]
soup = BeautifulSoup((ROOT / "datasets/apartments.html").read_text(encoding="utf-8"), "html.parser")
# 1. Atšķir galvenes no datu rindām.
print([tag.get_text(strip=True) for tag in soup.select("th")])
rows = soup.select("#apartments tbody tr")
print(len(rows))  # 5
# 2. Šūnas pirmajā rindā; tad cikls.
print([cell.get_text(strip=True) for cell in rows[0].select("td")])
apartments = []
for row in rows:
    cells = row.select("td")
    if len(cells) != 3:
        continue
    district, area, rent = [cell.get_text(strip=True) for cell in cells]
    try:
        area, rent = int(area), int(rent)
    except ValueError:
        continue
    if area <= 0 or rent < 0:
        continue
    apartments.append({"district": district, "area": area, "rent": rent})
for row in apartments:
    print(row["district"], round(row["rent"] / row["area"], 2))
print(sum(row["rent"] for row in apartments) / len(apartments))  # 570.0
