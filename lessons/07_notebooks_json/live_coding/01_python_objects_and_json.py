# Pasniedzējam: Paredzi city tipu un JSON teksta tipu. Salīdzini True/true un None/null; pārbaudi atjaunoto objektu.
import json

city = {"name": "Rīga", "capital": True, "note": None}
text = json.dumps(city, ensure_ascii=False, indent=2)
print(type(city), type(text))
print(text)
restored = json.loads(text)
print(type(restored), restored["capital"])
assert restored == city
