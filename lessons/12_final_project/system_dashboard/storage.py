"""5. posms — vēsture SQLite datubāzē (sk. 10. nodarbību).

Vienā minūtē saglabājam vienu rindu ar vidējām vērtībām. 30 dienās tās ir
43 200 rindas jeb aptuveni 3 MB. Vecākas rindas tiek dzēstas automātiski.
"""
import sqlite3
from contextlib import closing
from pathlib import Path

try:
    from .metrics import LAUKI
except ImportError:
    from metrics import LAUKI

GLABAT_SEKUNDES = 30 * 86400  # 30 diennaktis


class Kratuve:
    """Saglabā un nolasa minūšu mērījumus.

    Katrai darbībai atveram savu savienojumu: sqlite3 savienojumu nedrīkst
    kopīgot starp pavedieniem, bet mērītājs un tīmekļa lapa darbojas dažādos.
    """

    def __init__(self, cels):
        self.cels = Path(cels)
        # Kolonnu nosaukumi nāk no mūsu pašu konstantes LAUKI, nevis no lietotāja,
        # tāpēc tos drīkst ielikt SQL tekstā. Vērtības vienmēr nododam ar ?
        kolonnas = ", ".join(f"{lauks} REAL" for lauks in LAUKI)
        with closing(self._savienot()) as db, db:
            db.execute(
                "CREATE TABLE IF NOT EXISTS merijumi "
                f"(laiks INTEGER PRIMARY KEY, {kolonnas})"
            )

    def _savienot(self):
        return sqlite3.connect(self.cels, timeout=5)

    def saglabat(self, laiks, vertibas):
        """Saglabā vienas minūtes rindu un izdzēš novecojušās."""
        jautajuma_zimes = ", ".join("?" * (len(LAUKI) + 1))
        # "with closing(...)" aizver savienojumu; otrais "db" apstiprina
        # izmaiņas (commit) vai kļūdas gadījumā tās atceļ
        with closing(self._savienot()) as db, db:
            db.execute(
                f"INSERT OR REPLACE INTO merijumi (laiks, {', '.join(LAUKI)}) "
                f"VALUES ({jautajuma_zimes})",
                (laiks, *(vertibas[lauks] for lauks in LAUKI)),
            )
            db.execute(
                "DELETE FROM merijumi WHERE laiks < ?", (laiks - GLABAT_SEKUNDES,)
            )

    def nolasit(self, no_laika, solis=60):
        """Nolasa vēsturi kopš norādītā laika.

        solis - cik sekundes apvienot vienā punktā. 7 dienās ir 10 080 minūtes,
        bet grafikam pietiek ar dažiem simtiem punktu.
        """
        videjie = ", ".join(f"AVG({lauks}) AS {lauks}" for lauks in LAUKI)
        # Veselu skaitļu dalīšana noapaļo laiku uz leju līdz soļa sākumam
        with closing(self._savienot()) as db:
            db.row_factory = sqlite3.Row
            rindas = db.execute(
                f"SELECT laiks / ? * ? AS t, {videjie} FROM merijumi "
                "WHERE laiks >= ? GROUP BY t ORDER BY t",
                (solis, solis, no_laika),
            )
            return [dict(rinda) for rinda in rindas]
