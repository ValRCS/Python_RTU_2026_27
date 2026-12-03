"""A līmeņa uzdevumi; palaid šo failu no jebkuras mapes."""
import json
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "datasets"
todos = json.loads((DATA / "api_todos_sample.json").read_text(encoding="utf-8"))
recipes = json.loads((DATA / "api_recipes_sample.json").read_text(encoding="utf-8"))["recipes"]
# 1. Izdrukā pirmā uzdevuma id, title, completed.
# 2. Saskaiti 1. lietotāja pabeigtos uzdevumus.
# 3. Atlasi receptes, kuru sastāvdaļās ir potato.
# 4. Saglabā atlasītās receptes UTF-8 JSON failā.
