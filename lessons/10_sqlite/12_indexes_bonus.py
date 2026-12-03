from contextlib import closing
from database_tools import sample_db

with closing(sample_db()) as db:
    query = "EXPLAIN QUERY PLAN SELECT * FROM tasks WHERE user_id=?"
    print("Pirms:", db.execute(query,(1,)).fetchall())
    db.execute("CREATE INDEX IF NOT EXISTS idx_tasks_user ON tasks(user_id)")
    print("Pēc:", db.execute(query,(1,)).fetchall())
    # Mazā tabulā ātruma atšķirība nav nozīmīga; plāns var atšķirties.
