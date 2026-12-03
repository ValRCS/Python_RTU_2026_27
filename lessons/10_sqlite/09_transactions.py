from contextlib import closing
from tempfile import TemporaryDirectory
from pathlib import Path
from database_tools import connect,create_tables,add_task,list_tasks

with TemporaryDirectory() as folder:
    path = Path(folder) / "tasks.db"
    with closing(connect(path)) as db:
        create_tables(db)
        add_task(db, "Saglabāts")
        db.commit()
        add_task(db, "Atcelts")
        print("Pirms rollback:", len(list_tasks(db)))
        db.rollback()
    with closing(connect(path)) as db:
        print("Pēc atkārtotas atvēršanas:", list_tasks(db))
