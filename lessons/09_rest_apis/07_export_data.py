from pathlib import Path
from api_tools import load_sample, valid_recipes, find_ingredient, export_recipes

rows = find_ingredient(valid_recipes(load_sample("api_recipes_sample.json")), "potato")
folder = Path("output") / "lesson09"
export_recipes(rows, folder)
print("Saglabāti", len(rows), "ieraksti:", folder.resolve())
