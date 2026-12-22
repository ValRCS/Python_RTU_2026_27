"""Sistēmas panelis — Flask lietotne, kas tiešraidē rāda datora stāvokli.

Palaišana:
    python -m pip install -r requirements.txt
    python app.py                   atver http://127.0.0.1:5050/
    python app.py --port 5051       cits ports
    python app.py --bez-vestures    neveido datubāzi (nav 24 h un 7 d vēstures)
Apturi ar Ctrl+C.

Kā dati nonāk līdz lapai:
    metrics.py  ->  sampler.py  ->  app.py (JSON)  ->  static/dashboard.js
    (nomēra)        (atceras)       (nosūta)           (uzzīmē)
                        |
                        +-> storage.py (SQLite, viena rinda minūtē)

Sāc lasīt ar main() faila beigās.
"""
import argparse
import csv
import io
import logging
import math
import mimetypes
import socket
import sqlite3
import sys
import time
from datetime import datetime
from pathlib import Path

from flask import Flask, Response, render_template, request

try:
    from .metrics import LAUKI, sistemas_info
    from .sampler import ATRAIS_INTERVALS, VESTURES_SEKUNDES, Meritajs
    from .storage import Kratuve
except ImportError:
    from metrics import LAUKI, sistemas_info
    from sampler import ATRAIS_INTERVALS, VESTURES_SEKUNDES, Meritajs
    from storage import Kratuve

DATUBAZE = Path(__file__).resolve().parent / "vesture.db"

# Pieejamie laika diapazoni: nosaukums -> (ilgums sekundēs, grafika solis sekundēs)
DIAPAZONI = {
    "10m": (VESTURES_SEKUNDES, ATRAIS_INTERVALS),
    "24h": (24 * 3600, 120),
    "7d": (7 * 24 * 3600, 900),
}

# Windows failu tipus nosaka pēc reģistra, un dažos datoros .js tur ir "text/plain".
# Tad pārlūks skriptu neizpilda, tāpēc tipus norādām paši
mimetypes.add_type("text/javascript", ".js")
mimetypes.add_type("text/css", ".css")


def statistika(vertibas):
    """Mazākā, vidējā, lielākā vērtība un 95. procentile vai None.

    95. procentile: 95 % mērījumu nav lielāki par šo skaitli. Atšķirībā no
    maksimuma to neietekmē viens īss lēciens.
    """
    zinamas = sorted(v for v in vertibas if v is not None)
    if not zinamas:
        return None
    # ceil() noapaļo uz augšu; -1, jo saraksta indeksi sākas no 0
    vieta = math.ceil(0.95 * len(zinamas)) - 1
    return {
        "min": zinamas[0],
        "avg": sum(zinamas) / len(zinamas),
        "max": zinamas[-1],
        "p95": zinamas[vieta],
    }


def create_app(meritajs):
    """Izveido lietotni. Testos šeit var nodot mērītāju ar izdomātiem datiem."""
    app = Flask(__name__)
    # Atbildam tikai uz vietējām adresēm. Citādi sveša tīmekļa lapa ar viltotu
    # domēna nosaukumu varētu nolasīt šī datora datus
    app.config["TRUSTED_HOSTS"] = ["127.0.0.1", "localhost"]
    info = sistemas_info()

    def nolasit_punktus(diapazons, solis=None):
        """Diapazona punkti: 10 minūtes no atmiņas, pārējais no datubāzes."""
        ilgums, grafika_solis = DIAPAZONI[diapazons]
        no_laika = time.time() - ilgums
        if diapazons == "10m":
            # Pēc datora miega atmiņā var būt arī vecāki punkti
            return [p for p in meritajs.vesture() if p["t"] >= no_laika]
        if meritajs.kratuve is None:
            return []
        return meritajs.kratuve.nolasit(no_laika, solis or grafika_solis)

    @app.get("/")
    def index():
        return render_template("index.html")

    @app.get("/api/info")
    def api_info():
        return info

    @app.get("/api/live")
    def api_live():
        return meritajs.stavoklis()

    @app.get("/api/history")
    def api_history():
        diapazons = request.args.get("range", "10m")
        if diapazons not in DIAPAZONI:
            return {"error": f"Atļautie diapazoni: {', '.join(DIAPAZONI)}"}, 400
        ilgums, solis = DIAPAZONI[diapazons]
        # Statistiku rēķinām no visām minūtēm, nevis no grafikam apvienotajām
        visi = nolasit_punktus(diapazons, solis=60)
        punkti = visi if diapazons == "10m" else nolasit_punktus(diapazons)
        return {
            "range": diapazons,
            "seconds": ilgums,
            "step": solis,
            "now": time.time(),
            "saved": meritajs.kratuve is not None,
            "points": punkti,
            "stats": {
                lauks: statistika([p[lauks] for p in visi]) for lauks in LAUKI
            },
        }

    @app.get("/export.csv")
    def export_csv():
        diapazons = request.args.get("range", "10m")
        if diapazons not in DIAPAZONI:
            return {"error": f"Atļautie diapazoni: {', '.join(DIAPAZONI)}"}, 400
        # StringIO ir "fails" atmiņā: csv modulis tajā raksta kā parastā failā
        buferis = io.StringIO(newline="")
        rakstitajs = csv.writer(buferis)
        rakstitajs.writerow(("laiks", *LAUKI))
        for punkts in nolasit_punktus(diapazons, solis=60):
            laiks = datetime.fromtimestamp(punkts["t"]).strftime("%Y-%m-%d %H:%M:%S")
            vertibas = [
                "" if punkts[lauks] is None else round(punkts[lauks], 2)
                for lauks in LAUKI
            ]
            rakstitajs.writerow((laiks, *vertibas))
        nosaukums = f"sistema_{diapazons}_{datetime.now():%Y%m%d_%H%M%S}.csv"
        return Response(
            # utf-8-sig - tāpat kā system_info.py, lai Excel pazīst kodējumu
            buferis.getvalue().encode("utf-8-sig"),
            mimetype="text/csv",
            headers={"Content-Disposition": f'attachment; filename="{nosaukums}"'},
        )

    @app.after_request
    def galvenes(atbilde):
        """Papildu HTTP galvenes katrai atbildei."""
        # Pārlūks drīkst ielādēt tikai šīs pašas lietotnes failus
        atbilde.headers["Content-Security-Policy"] = "default-src 'self'"
        atbilde.headers["X-Content-Type-Options"] = "nosniff"
        if request.path.startswith("/api/"):
            # Mērījumi noveco pēc 2 sekundēm, tāpēc tos nedrīkst saglabāt kešatmiņā
            atbilde.headers["Cache-Control"] = "no-store"
        return atbilde

    return app


def ports_aiznemts(ports):
    """Vai šajā portā jau kāds atbild?

    Windows ļauj diviem serveriem klausīties vienā portā bez kļūdas paziņojuma,
    un tad nav skaidrs, kurš no tiem atbildēs. Tāpēc pārbaudām paši.
    """
    try:
        with socket.create_connection(("127.0.0.1", ports), timeout=0.5):
            return True
    except OSError:
        return False


def main():
    """Nolasa parametrus, palaiž mērītāju un tīmekļa serveri."""
    parseris = argparse.ArgumentParser(
        description="Rāda datora stāvokli tiešraidē pārlūkā."
    )
    parseris.add_argument(
        "--port", type=int, default=5050, help="ports (noklusējums: %(default)s)"
    )
    parseris.add_argument(
        "--bez-vestures", action="store_true", help="nesaglabāt vēsturi datubāzē"
    )
    # Ja izvadi novirza failā, vecāks Windows kodējums var nepazīt latviešu burtus
    sys.stdout.reconfigure(errors="replace")
    argumenti = parseris.parse_args()
    if not 1 <= argumenti.port <= 65535:
        parseris.error("--port jābūt no 1 līdz 65535")
    if ports_aiznemts(argumenti.port):
        sys.exit(
            f"Ports {argumenti.port} jau ir aizņemts. Varbūt panelis jau darbojas?\n"
            f"Izvēlies citu:  python app.py --port {argumenti.port % 65535 + 1}"
        )

    kratuve = None
    if not argumenti.bez_vestures:
        try:
            kratuve = Kratuve(DATUBAZE)
        except sqlite3.Error as kluda:
            # Piemēram, mapē nav rakstīšanas tiesību. Tiešraide darbosies tāpat
            print(f"Vēsture netiks saglabāta ({DATUBAZE}): {kluda}")

    meritajs = Meritajs(kratuve)
    meritajs.sakt()

    # Lapa datus prasa ik pēc 2 sekundēm - katru pieprasījumu terminālī nerādām
    logging.getLogger("werkzeug").setLevel(logging.WARNING)
    print(f"Sistēmas panelis: http://127.0.0.1:{argumenti.port}/  (Ctrl+C - apturēt)")
    # 127.0.0.1 - panelis pieejams tikai no šī datora.
    # debug nelietojam: tas programmu palaistu divreiz, un mērītu divi mērītāji
    try:
        create_app(meritajs).run(host="127.0.0.1", port=argumenti.port)
    finally:
        meritajs.apturet()


if __name__ == "__main__":
    main()
