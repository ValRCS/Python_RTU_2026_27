from contextlib import closing
from database_tools import sample_db

with closing(sample_db()) as db:
    cursor = db.cursor()
    cursor.execute("SELECT id,title FROM tasks ORDER BY id")
    print("Pirmais:", cursor.fetchone())
    print("Atlikušie:", cursor.fetchall())
    for row in db.execute("SELECT title,completed FROM tasks ORDER BY id"):
        print(row, type(row))
