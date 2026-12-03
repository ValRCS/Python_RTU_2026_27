# Pasniedzējam: Atšķir JSON sintakses kļūdu no neatbilstošas struktūras; pārrunā faila ceļu.
import json

for text in ['{"name": "Rīga",}', "{'name': 'Rīga'}", '{"name": "Rīga"}']:
    try:
        data = json.loads(text)
    except json.JSONDecodeError as error:
        print("Sintakses kļūda:", error.msg)
        continue
    # Derīgs JSON vēl nenozīmē gaidīto struktūru.
    if not isinstance(data, dict) or not isinstance(data.get("minutes"), int):
        print("Trūkst vesela skaitļa laukā minutes")
    else:
        print(data["minutes"])

try:
    with open("datasets/lesson07_nonexistent.json", encoding="utf-8") as file:
        json.load(file)
except FileNotFoundError:
    print("Fails nav atrasts; pārbaudi darba mapi un nosaukumu.")
