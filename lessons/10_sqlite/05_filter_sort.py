from contextlib import closing
from database_tools import sample_db

with closing(sample_db()) as db:
    for row in db.execute("""SELECT id,title FROM tasks
                             WHERE user_id=? AND completed=?
                             ORDER BY id DESC LIMIT 2""", (1,1)):
        print(row)
    print(db.execute("SELECT title FROM tasks WHERE title LIKE ?", ("%SQL%",)).fetchall())
