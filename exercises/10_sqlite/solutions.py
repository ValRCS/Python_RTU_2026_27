"""A1–A4 atsauces risinājums."""
import sqlite3
from contextlib import closing
from tempfile import TemporaryDirectory
from pathlib import Path

ROWS = [[1,1,"Read API docs",0],[2,1,"Install requests",1],[3,1,"Save JSON",1],[4,2,"Check status",0],[5,2,"Write a function",1]]

with TemporaryDirectory() as folder:
    path = Path(folder) / "practice.db"
    with closing(sqlite3.connect(path)) as db:
        db.execute("""CREATE TABLE IF NOT EXISTS tasks(id INTEGER PRIMARY KEY,
                    user_id INTEGER NOT NULL,title TEXT NOT NULL,
                    completed INTEGER NOT NULL CHECK(completed IN (0,1)))""")
        print("A1:", len(db.execute("PRAGMA table_info(tasks)").fetchall()))
        db.executemany("INSERT INTO tasks VALUES (?,?,?,?)", ROWS)
        db.commit()
        print("A2:", db.execute("SELECT COUNT(*) FROM tasks").fetchone()[0])
        print("A3:", db.execute("SELECT id FROM tasks WHERE completed=0 ORDER BY id").fetchall())
        print(db.execute("SELECT completed,COUNT(*) FROM tasks GROUP BY completed ORDER BY completed").fetchall())
        db.execute("UPDATE tasks SET completed=1 WHERE id=?", (4,))
        db.commit()
    with closing(sqlite3.connect(path)) as db:
        assert db.execute("SELECT completed FROM tasks WHERE id=?", (4,)).fetchone() == (1,)
        print("A4:",db.execute("SELECT COUNT(*) FROM tasks WHERE completed=1").fetchone()[0])
