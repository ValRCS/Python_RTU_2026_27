from contextlib import closing
from database_tools import connect, create_tables

with closing(connect()) as db:
    create_tables(db)
    db.execute("INSERT INTO tasks(user_id,title) VALUES (?,?)", (1, "Mācīties SQL"))
    db.executemany("INSERT INTO tasks(user_id,title) VALUES (?,?)",
                   [(1, "Lasīt"), (2, "Rakstīt")])
    db.commit()
    print(db.execute("SELECT id,title FROM tasks ORDER BY id").fetchall())
