from contextlib import closing
from database_tools import sample_db

with closing(sample_db()) as db:
    print("Laboti:", db.execute("UPDATE tasks SET completed=1 WHERE id=?", (4,)).rowcount)
    print("Dzēsti:", db.execute("DELETE FROM tasks WHERE id=?", (5,)).rowcount)
    db.commit()
    print(db.execute("SELECT id,completed FROM tasks ORDER BY id").fetchall())
