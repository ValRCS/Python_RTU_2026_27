import sqlite3
import unittest
from contextlib import closing
from tempfile import TemporaryDirectory
from pathlib import Path
from database_tools import (connect,create_tables,load_tasks,import_tasks,add_task,
                            list_tasks,finish_task,delete_task,statistics,sample_db)

class DatabaseTests(unittest.TestCase):
    def setUp(self):
        self.db = sample_db()
        self.addCleanup(self.db.close)

    def test_seed(self):
        self.assertEqual(len(list_tasks(self.db)),5)
        self.assertEqual(statistics(self.db),[(0,2),(1,3)])

    def test_filter(self):
        self.assertEqual([r[0] for r in list_tasks(self.db,0)],[1,4])

    def test_duplicate_import(self):
        finish_task(self.db,1)
        import_tasks(self.db,load_tasks())
        self.assertEqual(len(list_tasks(self.db)),5)
        self.assertEqual(list_tasks(self.db)[0][3],1)

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            import_tasks(self.db,[{"id":7,"userId":1,"title":"", "completed":False}])
        self.assertEqual(len(list_tasks(self.db)),5)

    def test_parameterization(self):
        title = "O'Connor; DROP TABLE tasks; --"
        key = add_task(self.db,title)
        self.assertEqual(self.db.execute("SELECT title FROM tasks WHERE id=?",(key,)).fetchone(),(title,))

    def test_update_delete(self):
        self.assertEqual(finish_task(self.db,4),1)
        self.assertEqual(delete_task(self.db,5),1)
        self.assertEqual(delete_task(self.db,999),0)
        self.assertEqual(statistics(self.db),[(0,1),(1,3)])

    def test_rollback(self):
        add_task(self.db,"Atcelts")
        self.db.rollback()
        self.assertEqual(len(list_tasks(self.db)),5)

    def test_persistence(self):
        with TemporaryDirectory() as folder:
            path=Path(folder)/"tasks.db"
            with closing(connect(path)) as db:
                create_tables(db)
                add_task(db,"Saglabāts")
                db.commit()
            with closing(connect(path)) as db:
                self.assertEqual(list_tasks(db),[(1,1,"Saglabāts",0)])

    def test_constraints(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("UPDATE tasks SET completed=2 WHERE id=1")

    def test_foreign_key(self):
        with closing(connect()) as db:
            db.executescript("CREATE TABLE users(id INTEGER PRIMARY KEY); CREATE TABLE child(user_id INTEGER REFERENCES users(id));")
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute("INSERT INTO child VALUES(99)")

if __name__ == "__main__":
    unittest.main()
