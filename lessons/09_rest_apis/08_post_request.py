"""Tikai mācību API; serveris izmaiņas pastāvīgi nesaglabā."""
import sys
import requests

payload = {"userId": 1, "title": "Learn APIs", "completed": False}
if "--live" in sys.argv:
    response = requests.post("https://jsonplaceholder.typicode.com/todos",
                             json=payload, timeout=10)
    response.raise_for_status()
    print(response.status_code, response.json())
else:
    print("Simulēts 201 Created:", {**payload, "id": 201})
