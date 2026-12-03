from contextlib import closing
from tempfile import TemporaryDirectory
from pathlib import Path
import sqlite3

# Pagaidu mape: droši atkārtot, nekas netiek pārrakstīts.
with TemporaryDirectory() as folder:
    path = Path(folder) / "tasks.db"
    with closing(sqlite3.connect(path)) as db:
        print("Datubāze:", path.name, path.exists())
    print("Fails saglabāts:", path.exists())
