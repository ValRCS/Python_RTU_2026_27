"""Testi mapei system_dashboard. Aprēķini - ar izdomātiem datiem, beigās - īsts serveris."""
import csv
import io
import json
import socket
import subprocess
import sys
import tempfile
import time
import unittest
import urllib.error
import urllib.request
from pathlib import Path
from unittest import mock

from system_dashboard import metrics
from system_dashboard.app import create_app, statistika
from system_dashboard.sampler import Meritajs, atrums, videjais
from system_dashboard.storage import GLABAT_SEKUNDES, Kratuve

MAPE = Path(__file__).resolve().parent / "system_dashboard"


def punkts(t, cpu=10.0, **citi):
    """Izveido vēstures punktu; nenorādītie lauki ir None."""
    return {"t": t, **dict.fromkeys(metrics.LAUKI), "cpu": cpu, **citi}


class AprekinuTests(unittest.TestCase):
    def test_atrums(self):
        self.assertEqual(atrums(1000, 5000, 2), 2000)
        self.assertEqual(atrums(1000, 1000, 2), 0)

    def test_nezinams_atrums_nav_nulle(self):
        self.assertIsNone(atrums(None, 5000, 2))
        self.assertIsNone(atrums(5000, 100, 2))  # skaitītājs sācies no jauna
        self.assertIsNone(atrums(1, 2, 0))

    def test_videjais_izlaiz_none(self):
        self.assertEqual(videjais([10, None, 20]), 15)
        self.assertIsNone(videjais([None, None]))

    def test_statistika(self):
        rezultats = statistika([None, *range(1, 101)])
        self.assertEqual(rezultats, {"min": 1, "avg": 50.5, "max": 100, "p95": 95})
        self.assertEqual(statistika([7])["p95"], 7)
        self.assertIsNone(statistika([None]))

    def test_procesu_grupesana(self):
        rezultats = metrics.grupet_procesus(
            [("a", 1.0, 500), ("b", 5.0, 100), ("a", 2.0, 500)], skaits=1
        )
        self.assertEqual(rezultats["by_cpu"][0]["name"], "b")
        self.assertEqual(
            rezultats["by_ram"], [{"name": "a", "count": 2, "cpu": 3.0, "ram": 1000}]
        )

    def test_bez_frekvences(self):
        """Dažos Mac datoros psutil.cpu_freq nemaz nav."""
        # create=True: aizstāj funkciju arī tad, ja tās šajā datorā tiešām nav
        with mock.patch.object(
            metrics.psutil, "cpu_freq", create=True, side_effect=AttributeError
        ):
            self.assertIsNone(metrics.procesors()["freq_mhz"])

    def test_tikla_saskarnes(self):
        for nosaukums in ("lo", "Loopback Pseudo-Interface 1", "vEthernet (WSL)"):
            self.assertFalse(metrics.ir_ists_tikls(nosaukums), nosaukums)
        for nosaukums in ("Wi-Fi", "Ethernet", "eth0", "Local Area Connection"):
            self.assertTrue(metrics.ir_ists_tikls(nosaukums), nosaukums)


class DatubazesTests(unittest.TestCase):
    def setUp(self):
        mape = tempfile.TemporaryDirectory()
        self.addCleanup(mape.cleanup)
        self.kratuve = Kratuve(Path(mape.name) / "tests.db")

    def test_apvieno_soli(self):
        for laiks, cpu in ((600, 10), (660, 30), (1200, 50)):
            self.kratuve.saglabat(laiks, punkts(laiks, cpu))
        rindas = self.kratuve.nolasit(0, solis=600)
        self.assertEqual([(r["t"], r["cpu"]) for r in rindas], [(600, 20), (1200, 50)])
        self.assertIsNone(rindas[0]["net_up"])

    def test_dzes_vecas_rindas(self):
        self.kratuve.saglabat(60, punkts(60))
        jauns = 120 + GLABAT_SEKUNDES
        self.kratuve.saglabat(jauns, punkts(jauns))
        self.assertEqual([r["t"] for r in self.kratuve.nolasit(0)], [jauns])

    def test_minutes_videjais(self):
        meritajs = Meritajs(self.kratuve)
        for laiks, cpu in ((60.0, 10), (90.0, 20), (120.5, 99)):
            meritajs._krat_minuti(punkts(laiks, cpu))
        # Otrā minūte vēl nav beigusies, tāpēc saglabāta ir tikai pirmā
        rindas = self.kratuve.nolasit(0)
        self.assertEqual([(r["t"], r["cpu"]) for r in rindas], [(60, 15)])


class MarsrutuTests(unittest.TestCase):
    """HTTP testi bez pavedieniem: mērītājā ieliekam gatavus datus."""

    def setUp(self):
        mape = tempfile.TemporaryDirectory()
        self.addCleanup(mape.cleanup)
        self.meritajs = Meritajs(Kratuve(Path(mape.name) / "tests.db"))
        tagad = time.time()
        self.meritajs._vesture.extend(
            [punkts(tagad - 5000, 99), punkts(tagad - 4, 10), punkts(tagad - 2, 30)]
        )
        minute = int(tagad // 60) * 60 - 3600
        self.meritajs.kratuve.saglabat(minute, punkts(minute, 40))
        self.klients = create_app(self.meritajs).test_client()

    def test_lapa(self):
        atbilde = self.klients.get("/")
        self.assertEqual(atbilde.status_code, 200)
        self.assertIn("Sistēmas panelis", atbilde.text)

    def test_javascript_tips(self):
        """Windows reģistrā .js mēdz būt text/plain; tad lapa nedarbotos."""
        with self.klients.get("/static/dashboard.js") as atbilde:
            self.assertEqual(atbilde.mimetype, "text/javascript")

    def test_vesture_10_minutes(self):
        dati = self.klients.get("/api/history").get_json()
        self.assertEqual([p["cpu"] for p in dati["points"]], [10, 30])
        self.assertEqual(dati["stats"]["cpu"]["avg"], 20)
        self.assertIsNone(dati["stats"]["net_up"])

    def test_vesture_no_datubazes(self):
        for diapazons in ("24h", "7d"):
            dati = self.klients.get(f"/api/history?range={diapazons}").get_json()
            self.assertEqual([p["cpu"] for p in dati["points"]], [40])

    def test_bez_vestures(self):
        klients = create_app(Meritajs()).test_client()
        dati = klients.get("/api/history?range=24h").get_json()
        self.assertEqual((dati["points"], dati["saved"]), ([], False))
        self.assertEqual(klients.get("/api/live").get_json(), {})

    def test_nederigi_pieprasijumi(self):
        self.assertEqual(self.klients.get("/api/history?range=1y").status_code, 400)
        self.assertEqual(self.klients.get("/export.csv?range=1y").status_code, 400)
        self.assertEqual(self.klients.post("/api/live").status_code, 405)

    def test_svess_domens(self):
        atbilde = self.klients.get("/api/live", headers={"Host": "evil.example"})
        self.assertEqual(atbilde.status_code, 400)

    def test_csv(self):
        atbilde = self.klients.get("/export.csv?range=10m")
        self.assertIn("attachment", atbilde.headers["Content-Disposition"])
        teksts = atbilde.data.decode("utf-8-sig")
        rindas = list(csv.DictReader(io.StringIO(teksts, newline="")))
        self.assertEqual([r["cpu"] for r in rindas], ["10", "30"])
        self.assertEqual(rindas[0]["net_up"], "")  # nezināms, nevis 0


class IstaisServerisTests(unittest.TestCase):
    """Palaiž app.py tā, kā to dara lietotājs, un gaida īstus mērījumus."""

    def test_serveris_mera(self):
        with socket.socket() as ligzda:
            ligzda.bind(("127.0.0.1", 0))  # 0 - sistēma izvēlas brīvu portu
            ports = ligzda.getsockname()[1]
        komanda = [sys.executable, "app.py", "--port", str(ports), "--bez-vestures"]
        with tempfile.TemporaryFile() as izvade:
            serveris = subprocess.Popen(
                komanda, cwd=MAPE, stdout=izvade, stderr=subprocess.STDOUT
            )
            try:
                dati = self.gaidit(f"http://127.0.0.1:{ports}/api/live", serveris)
                # Otrs serveris tajā pašā portā nedrīkst klusi sākt darbu
                otrs = subprocess.run(komanda, cwd=MAPE, capture_output=True, timeout=30)
            finally:
                serveris.terminate()
                serveris.wait(timeout=10)
                izvade.seek(0)
                teksts = izvade.read().decode(errors="replace")
        self.assertNotIn("Traceback", teksts)
        self.assertEqual(otrs.returncode, 1)
        self.assertTrue(dati["cpu"]["cores"])
        self.assertTrue(all(0 <= v <= 100 for v in dati["cpu"]["cores"]))
        self.assertTrue(0 < dati["ram"]["percent"] <= 100)
        self.assertGreater(dati["processes"]["total"], 0)
        self.assertNotIn(
            "System Idle Process", [g["name"] for g in dati["processes"]["by_cpu"]]
        )
        self.assertGreater(dati["disks"][0]["total"], 0)
        self.assertIsNotNone(dati["rates"]["net_down"])
        self.assertGreater(dati["processes"]["self"]["ram"], 0)
        # Bez garumzīmēm: Windows žurnāla kodējums (cp1252) tās var nepazīt
        print("\nPanelis pats:", dati["processes"]["self"], "procesi:", dati["processes"]["total"])

    def gaidit(self, adrese, serveris):
        """Gaida līdz 60 sekundēm, līdz ir visi mērījumi, arī ātrums."""
        beigas = time.monotonic() + 60
        dati = {}
        while time.monotonic() < beigas and serveris.poll() is None:
            try:
                with urllib.request.urlopen(adrese, timeout=5) as atbilde:
                    dati = json.load(atbilde)
            except (urllib.error.URLError, OSError):
                pass  # serveris vēl startē
            if (
                {"t", "processes", "disks"} <= dati.keys()
                and dati["rates"]["net_down"] is not None
            ):
                return dati
            time.sleep(0.5)
        self.fail(f"Serveris nesniedza pilnus datus. Pēdējā atbilde: {dati}")


if __name__ == "__main__":
    unittest.main()
