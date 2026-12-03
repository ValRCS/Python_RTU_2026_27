import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as db:
    db.execute("CREATE TABLE tasks(id INTEGER PRIMARY KEY, title TEXT NOT NULL)")
    for sql, params in [
        ("SELEC * FROM tasks", ()),
        ("SELECT missing FROM tasks", ()),
        ("INSERT INTO tasks(title) VALUES (?)", ()),
        ("INSERT INTO tasks(title) VALUES (?)", (None,)),
    ]:
        try:
            db.execute(sql, params)
        except sqlite3.Error as error:
            print(type(error).__name__, error)
    db.rollback()
    print("Risinājums:", db.execute("SELECT * FROM tasks").fetchall())
