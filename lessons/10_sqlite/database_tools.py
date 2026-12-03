"""Atkārtoti izmantojamas SQLite funkcijas. Darījumu apstiprina izsaucējs."""
import json
import sqlite3
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "datasets"
SCHEMA = """
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL,
    title TEXT NOT NULL CHECK (length(trim(title)) > 0),
    completed INTEGER NOT NULL DEFAULT 0 CHECK (completed IN (0, 1))
)
"""

def connect(path=":memory:"):
    db = sqlite3.connect(path)
    db.execute("PRAGMA foreign_keys = ON")
    return db

def create_tables(db):
    db.execute(SCHEMA)

def load_tasks(path=DATA / "api_todos_sample.json"):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def import_tasks(db, records):
    # Vispirms pārbauda visu ievadi; importē tikai derīgus ierakstus.
    values = []
    for row in records:
        if (type(row["id"]) is not int or row["id"] <= 0
            or type(row["userId"]) is not int or row["userId"] <= 0
            or not isinstance(row["title"], str) or not row["title"].strip()
            or type(row["completed"]) is not bool):
            raise ValueError("Nederīgs uzdevuma ieraksts")
        values.append((row["id"], row["userId"], row["title"], int(row["completed"])))
    # Esošos ID nemaina: atkārtots imports nepārraksta lietotāja labojumus.
    db.executemany("""INSERT INTO tasks(id, user_id, title, completed)
                      VALUES (?, ?, ?, ?) ON CONFLICT(id) DO NOTHING""", values)

def add_task(db, title, user_id=1):
    if not title.strip():
        raise ValueError("Nosaukums nedrīkst būt tukšs")
    return db.execute("INSERT INTO tasks(user_id, title) VALUES (?, ?)",
                      (user_id, title.strip())).lastrowid

def list_tasks(db, completed=None):
    if completed is None:
        return db.execute("SELECT id, user_id, title, completed FROM tasks ORDER BY id").fetchall()
    return db.execute("SELECT id, user_id, title, completed FROM tasks WHERE completed=? ORDER BY id",
                      (completed,)).fetchall()

def finish_task(db, task_id):
    return db.execute("UPDATE tasks SET completed=1 WHERE id=?", (task_id,)).rowcount

def delete_task(db, task_id):
    return db.execute("DELETE FROM tasks WHERE id=?", (task_id,)).rowcount

def statistics(db):
    return db.execute("SELECT completed, COUNT(*) FROM tasks GROUP BY completed ORDER BY completed").fetchall()

def sample_db():
    db = connect()
    create_tables(db)
    import_tasks(db, load_tasks())
    db.commit()
    return db
