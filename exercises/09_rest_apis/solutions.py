import json
from pathlib import Path
from collections import Counter

DATA = Path(__file__).resolve().parents[2] / "datasets"
todos = json.loads((DATA / "api_todos_sample.json").read_text(encoding="utf-8"))
recipes = json.loads((DATA / "api_recipes_sample.json").read_text(encoding="utf-8"))["recipes"]
first = todos[0]
print(first["id"], first["title"], first["completed"])
print(sum(1 for row in todos if row["userId"] == 1 and row["completed"]))
selected = [r for r in recipes if any("potato" in s.lower() for s in r["ingredients"])]
print([r["name"] for r in selected])
Path("selected_recipes.json").write_text(json.dumps(selected, ensure_ascii=False, indent=2), encoding="utf-8")
print(Counter(s.lower() for r in recipes for s in r["ingredients"]).most_common(5))
