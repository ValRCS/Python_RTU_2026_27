from contextlib import closing
from database_tools import connect,create_tables,load_tasks,import_tasks,list_tasks

with closing(connect()) as db:
    create_tables(db)
    rows = load_tasks()
    with db:
        import_tasks(db,rows)
        import_tasks(db,rows)
    print("Pēc diviem importiem:", len(list_tasks(db)))
    print("Pabeigtie:", list_tasks(db,1))
