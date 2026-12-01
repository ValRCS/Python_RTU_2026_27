from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
# Nepieciešams pandas[html]; tikai papildu demonstrācija.
tables = pd.read_html(str(ROOT / "datasets/apartments.html"), attrs={"id": "apartments"})
df = tables[0]
print(df)
print(df["Īre, EUR"].mean())  # 570
print(df.assign(**{"EUR/m²": df["Īre, EUR"] / df["Platība, m²"]}).sort_values("EUR/m²"))
