import sys
from api_tools import TODOS_URL, get_json, load_sample

params = {"userId": 1, "completed": "true"}
if "--live" in sys.argv:
    tasks = get_json(TODOS_URL, params)
else:
    tasks = [row for row in load_sample("api_todos_sample.json")
             if row["userId"] == 1 and row["completed"]]
for task in tasks:
    print(task["title"])
print("Pabeigti:", len(tasks))
