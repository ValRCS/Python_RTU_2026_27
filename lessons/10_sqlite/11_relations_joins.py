from contextlib import closing
from database_tools import connect,load_tasks,import_tasks

with closing(connect()) as db:
    db.executescript("""
    CREATE TABLE users(id INTEGER PRIMARY KEY, name TEXT NOT NULL);
    CREATE TABLE tasks(id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL REFERENCES users(id),
                       title TEXT NOT NULL, completed INTEGER NOT NULL CHECK(completed IN (0,1)));
    """)
    db.executemany("INSERT INTO users VALUES (?,?)", [(1,"Anna"),(2,"Jānis"),(3,"Līga")])
    import_tasks(db,load_tasks())
    db.commit()
    print(db.execute("""SELECT users.name,tasks.title FROM tasks
                         JOIN users ON tasks.user_id=users.id ORDER BY tasks.id""").fetchall())
    print(db.execute("""SELECT users.name,COUNT(tasks.id) FROM users
                         LEFT JOIN tasks ON tasks.user_id=users.id
                         GROUP BY users.id ORDER BY users.id""").fetchall())
