"""Pēc noklusējuma lokāls piemērs; --live veic īstu GET."""
import sys
from api_tools import TODOS_URL, get_json, load_sample

if "--live" in sys.argv:
    todo = get_json(TODOS_URL + "/1")
else:
    todo = load_sample("api_todos_sample.json")[0]
print(type(todo), todo)
print(todo["title"], todo["completed"])
