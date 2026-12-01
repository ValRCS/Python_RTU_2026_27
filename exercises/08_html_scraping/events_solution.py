import csv
import json
from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[2]
html = (ROOT / "datasets/riga_events.html").read_text(encoding="utf-8")
soup = BeautifulSoup(html, "html.parser")

events = []
for card in soup.select("section.event-card"):
    events.append({"name": card.select_one(".event-name").get_text(strip=True),
                   "venue": card.select_one(".venue").get_text(strip=True),
                   "date": card.select_one("time")["datetime"],
                   "price": float(card.select_one(".ticket").get_text(strip=True))})
free = [row for row in events if row["price"] == 0]
total = sum(row["price"] for row in events)
assert len(events) == 5 and len(free) == 2 and total == 37.5
print(f"Pasākumi: {len(events)}, bezmaksas: {len(free)}, kopā: {total:.2f}, vidēji: {total/len(events):.2f}")
for row in free:
    print(row["name"])
output = ROOT / "output"
output.mkdir(exist_ok=True)
with (output / "events.json").open("w", encoding="utf-8") as file:
    json.dump(events, file, ensure_ascii=False, indent=2)
with (output / "events.json").open(encoding="utf-8") as file:
    assert json.load(file) == events
with (output / "events.csv").open("w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "venue", "date", "price"])
    writer.writeheader()
    writer.writerows(events)
with (output / "events.csv").open(encoding="utf-8", newline="") as file:
    rows = list(csv.DictReader(file))
    for row in rows:
        row["price"] = float(row["price"])
    assert rows == events
