from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[2]
html = (ROOT / "datasets/riga_events.html").read_text(encoding="utf-8")
soup = BeautifulSoup(html, "html.parser")

# 1. Ar Inspect atrodi ieraksta un lauku selektorus.
# 2. Izveido list[dict] ar name, venue, date, price (float).
# 3. Atlasi bezmaksas pasākumus; aprēķini kopējo un vidējo cenu.
# 4. Saglabā JSON vai CSV, nolasi atpakaļ un pārbaudi.
events = []
print(soup.h1.get_text(strip=True))
