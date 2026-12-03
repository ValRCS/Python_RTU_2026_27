"""9. nodarbība — tīkla ieguve un datu apstrāde atsevišķi."""
import csv
import json
import math
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "datasets"
TODOS_URL = "https://jsonplaceholder.typicode.com/todos"
RECIPES_URL = "https://dummyjson.com/recipes"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


def load_sample(name):
    """Ielasa kursa fiktīvos, nemainīgos datus."""
    with (DATA / name).open(encoding="utf-8") as file:
        return json.load(file)


def get_json(url, params=None):
    """Tīkla kļūdas un nederīgs JSON tiek nodoti izsaucējam."""
    import requests

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    return response.json()


def valid_recipes(data):
    """Pārbauda sagaidāmo struktūru; nederīgus ierakstus izlaiž."""
    if not isinstance(data, dict) or not isinstance(data.get("recipes"), list):
        raise ValueError("Gaidīta vārdnīca ar recipes sarakstu")
    result = []
    for row in data["recipes"]:
        if not isinstance(row, dict):
            continue
        name = row.get("name")
        ingredients = row.get("ingredients")
        minutes = row.get("cookTimeMinutes")
        rating = row.get("rating")
        if (isinstance(name, str) and name.strip()
                and isinstance(ingredients, list)
                and all(isinstance(item, str) for item in ingredients)
                and type(minutes) in (int, float) and math.isfinite(minutes)
                and minutes >= 0
                and type(rating) in (int, float) and math.isfinite(rating)
                and 0 <= rating <= 5):
            result.append(row)
    return result


def find_ingredient(recipes, query):
    """Meklē teksta fragmentu neatkarīgi no burtu reģistra."""
    query = query.strip().casefold()
    if not query:
        return []
    return [row for row in recipes
            if any(query in item.casefold() for item in row["ingredients"])]


def ingredient_counts(recipes):
    return Counter(item.casefold() for row in recipes
                   for item in row["ingredients"])


def export_recipes(rows, folder):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    with (folder / "selected_recipes.json").open("w", encoding="utf-8") as file:
        json.dump(rows, file, ensure_ascii=False, indent=2)
    with (folder / "selected_recipes.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "cookTimeMinutes", "rating"])
        writer.writeheader()
        for row in rows:
            writer.writerow({key: row[key] for key in writer.fieldnames})


def weather_pairs(data):
    hourly = data["hourly"]
    times, temps = hourly["time"], hourly["temperature_2m"]
    if len(times) != len(temps):
        raise ValueError("Laiku un temperatūru skaits nesakrīt")
    return [(time, temp) for time, temp in zip(times, temps)
            if type(temp) in (int, float) and math.isfinite(temp)]
