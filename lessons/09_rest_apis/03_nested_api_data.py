from api_tools import load_sample

data = load_sample("api_recipes_sample.json")
print(type(data), list(data))
recipes = data["recipes"]
print(type(recipes), len(recipes))
first = recipes[0]
print(first["name"], first["ingredients"][0])
print("Kopā avotā:", data["total"])
