from contextlib import closing
from database_tools import sample_db

with closing(sample_db()) as db:
    title = "O'Connor: mācīties SQL"
    db.execute("INSERT INTO tasks(user_id,title) VALUES (?,?)", (1,title))
    db.commit()
    print(db.execute("SELECT title FROM tasks WHERE title=?", (title,)).fetchone())
    # Neveido SQL ar f-virknēm no lietotāja ievades!
