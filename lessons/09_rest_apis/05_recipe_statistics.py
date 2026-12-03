from api_tools import load_sample, valid_recipes, ingredient_counts

recipes = valid_recipes(load_sample("api_recipes_sample.json"))
if recipes:
    print("Vidējais laiks:", sum(r["cookTimeMinutes"] for r in recipes) / len(recipes))
    print("Augstākais vērtējums:", max(recipes, key=lambda r: r["rating"])["name"])
print("TOP 5:", ingredient_counts(recipes).most_common(5))
