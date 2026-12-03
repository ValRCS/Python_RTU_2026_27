from contextlib import closing
from database_tools import sample_db

with closing(sample_db()) as db:
    print("Kopā:", db.execute("SELECT COUNT(*) FROM tasks").fetchone()[0])
    print("Pa statusiem:", db.execute("SELECT completed,COUNT(*) FROM tasks GROUP BY completed ORDER BY completed").fetchall())
    print("Pa lietotājiem:", db.execute("SELECT user_id,SUM(completed),AVG(completed) FROM tasks GROUP BY user_id ORDER BY user_id").fetchall())
