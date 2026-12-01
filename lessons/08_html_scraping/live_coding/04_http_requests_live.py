from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parents[3]
url = "https://valrcs.github.io/Python_RTU_2026_27/datasets/book_catalog.html"
# Viens GET; bez atkārtotu pieprasījumu cikla.
try:
    response = requests.get(url, timeout=10)
    print("Statuss:", response.status_code)
    print("Content-Type:", response.headers.get("Content-Type"))
    response.raise_for_status()
    html = response.text
except requests.RequestException as error:
    print("Tīkla kļūda, lietojam lokālo kopiju:", error)
    html = (ROOT / "datasets/book_catalog.html").read_text(encoding="utf-8")
print(type(html), html[:200])
