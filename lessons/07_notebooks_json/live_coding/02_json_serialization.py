# Pasniedzējam: Salīdzini noklusējuma izvadi un ensure_ascii=False. Paredzi, kāpēc kopu nevar tieši serializēt.
import json

city = {"name": "Rīga", "capital": True}
print(json.dumps(city))
print(json.dumps(city, ensure_ascii=False, indent=2))
# Vienpēdiņas Python virknē nav daļa no JSON teksta.
text = '{"name": "Rīga", "capital": true}'
print(json.loads(text)["name"])
try:
    json.dumps({"Rīga", "Cēsis"})
except TypeError as error:
    print("Kopa nav tieši serializējama:", error)
