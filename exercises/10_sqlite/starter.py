"""A1–A4. Papildini TODO vietas; dati ir fiktīvi."""
import sqlite3
from contextlib import closing
from tempfile import TemporaryDirectory
from pathlib import Path

ROWS = [[1,1,"Read API docs",0],[2,1,"Install requests",1],[3,1,"Save JSON",1],[4,2,"Check status",0],[5,2,"Write a function",1]]

with TemporaryDirectory() as folder:
    path = Path(folder) / "practice.db"
    with closing(sqlite3.connect(path)) as db:
        # TODO A1: CREATE TABLE ...
        # TODO A2: executemany ... un commit
        # TODO A3: SELECT ... WHERE, ORDER BY, GROUP BY
        # TODO A4: UPDATE ar ? un commit
        pass
    with closing(sqlite3.connect(path)) as db:
        # TODO A4: pārbaudi id=4 pēc atkārtotas atvēršanas
        pass
