"""Pandas alternatīva esošajam 6 recepšu paraugam."""
import json
from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parents[2] / "datasets"
recipes = json.loads((DATA / "api_recipes_sample.json").read_text(encoding="utf-8"))["recipes"]
df = pd.DataFrame(recipes)
ingredients = df[["id", "ingredients"]].explode("ingredients")
ingredients["ingredients"] = ingredients["ingredients"].str.casefold()
potato_ids = ingredients.loc[ingredients["ingredients"].str.contains("potato", regex=False), "id"]
selected = df[df["id"].isin(potato_ids)]
assert len(selected) == 3
assert len(df[df["cookTimeMinutes"] <= 20]) == 4
assert ingredients["ingredients"].value_counts().loc["salt"] == 4
print(selected[["name", "cookTimeMinutes", "rating"]])
print(df["cookTimeMinutes"].mean())
print(ingredients["ingredients"].value_counts())
out = Path("output") / "lesson09_pandas_exercise"
out.mkdir(parents=True, exist_ok=True)
selected[["name", "cookTimeMinutes", "rating"]].to_csv(out / "potato_recipes.csv", index=False, encoding="utf-8-sig")
assert len(pd.read_csv(out / "potato_recipes.csv")) == 3
