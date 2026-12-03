from api_tools import load_sample, valid_recipes, find_ingredient

recipes = valid_recipes(load_sample("api_recipes_sample.json"))
quick = []
for recipe in recipes:
    if recipe["cookTimeMinutes"] <= 20:
        quick.append(recipe)
print("Ātras receptes:", len(quick))
print("Kartupeļi:", [r["name"] for r in find_ingredient(recipes, "potato")])
