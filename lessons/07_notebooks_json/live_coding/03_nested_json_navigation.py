# Pasniedzējam: Atver JSON un izpēti ārējo dict, tad list. Atrodi burkānu pa vienam indeksam; sagaidāmas divas ātrās receptes.
import json

with open("datasets/recipes.json", encoding="utf-8") as file:
    data = json.load(file)

print(type(data), type(data["recipes"]))
print(data["recipes"][0]["name"])
print(data["recipes"][0]["ingredients"][1])

for recipe in data["recipes"]:
    if recipe["minutes"] < 30:
        print(recipe["name"], recipe["minutes"])
