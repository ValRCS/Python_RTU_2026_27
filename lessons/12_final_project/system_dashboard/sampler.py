"""2. posms — mērītājs, kas fonā regulāri ievāc datus.

Kāpēc nemērīt tieši Flask maršrutā? psutil.cpu_percent() salīdzina ar iepriekšējo
izsaukumu TAJĀ PAŠĀ pavedienā, bet Flask katram pieprasījumam izmanto jaunu
pavedienu. Tad ik pa laikam rezultāts būtu 0.0, lai gan procesors ir noslogots.
Programma nekļūdās ar kļūdas paziņojumu - tā klusi parāda nepatiesību.

Tāpēc mēra tikai fona pavedieni, bet tīmekļa lapa nolasa pēdējo rezultātu.
Pavediens (thread) ir programmas daļa, kas darbojas vienlaikus ar pārējo.
"""
import logging
import threading
import time
from collections import deque

# Vienu un to pašu failu var gan palaist no app.py, gan importēt testos
try:
    from . import metrics
except ImportError:
    import metrics

ATRAIS_INTERVALS = 2  # sekundes: procesors, atmiņa, tīkls, diska ātrums
PROCESU_INTERVALS = 5  # procesu saraksta nolasīšana ir lēnāka
DISKU_INTERVALS = 30  # brīvā vieta diskā mainās lēni
VESTURES_SEKUNDES = 600  # cik ilgu vēsturi glabāt atmiņā (10 minūtes)


def atrums(ieprieks, tagad, sekundes):
    """Baiti sekundē starp diviem skaitītāja rādījumiem vai None."""
    if ieprieks is None or tagad is None or sekundes <= 0:
        return None
    if tagad < ieprieks:
        return None  # skaitītājs sācies no jauna, piemēram, atvienota tīkla karte
    return (tagad - ieprieks) / sekundes


def videjais(vertibas):
    """Vidējais aritmētiskais, neņemot vērā None."""
    zinamas = [v for v in vertibas if v is not None]
    return sum(zinamas) / len(zinamas) if zinamas else None


class Meritajs:
    """Ievāc mērījumus un glabā pēdējo stāvokli un 10 minūšu vēsturi."""

    def __init__(self, kratuve=None):
        # kratuve - storage.Kratuve objekts vai None, ja vēsturi nesaglabā
        self.kratuve = kratuve
        # deque ar maxlen: pievienojot jaunu elementu, vecākais pats pazūd
        self._vesture = deque(maxlen=VESTURES_SEKUNDES // ATRAIS_INTERVALS)
        self._stavoklis = {}
        # Slēdzene (lock): datus vienlaikus maina vai lasa tikai viens pavediens
        self._sledzene = threading.Lock()
        self._apturet = threading.Event()
        # Iepriekšējais skaitītāju rādījums un tā laiks - ātruma aprēķinam
        self._ieprieks = None
        self._ieprieks_laiks = None
        # Pašreizējās minūtes punkti, no kuriem izveido vienu rindu datubāzē
        self._minute = None
        self._minutes_punkti = []

    # ----- Pavedienu vadība -----

    def sakt(self):
        """Palaiž trīs neatkarīgus pavedienus.

        Ja procesu saraksts vai disks atbild lēni, grafiks tāpēc neapstājas.
        """
        for sagatavot, darbs, intervals in (
            (metrics.procesors, self.atrais, ATRAIS_INTERVALS),
            (metrics.procesi, self.procesi, PROCESU_INTERVALS),
            (None, self.diski, DISKU_INTERVALS),
        ):
            # daemon=True: pavediens beidzas kopā ar programmu (Ctrl+C)
            threading.Thread(
                target=self._atkartot, args=(sagatavot, darbs, intervals), daemon=True
            ).start()

    def apturet(self):
        """Liek visiem pavedieniem beigt darbu."""
        self._apturet.set()

    def _atkartot(self, sagatavot, darbs, intervals):
        """Atkārto darbu ik pēc norādītā sekunžu skaita, līdz mērītāju aptur."""
        if sagatavot is not None:
            # Pirmais procesora mērījums ir nederīgs, tāpēc to izmetam
            self._drosi(sagatavot)
            self._apturet.wait(1)
        while not self._apturet.is_set():
            sakums = time.monotonic()
            self._drosi(darbs)
            pagajis = time.monotonic() - sakums
            # wait() ir kā sleep(), tikai to var pārtraukt ar apturet()
            self._apturet.wait(max(0.1, intervals - pagajis))

    @staticmethod
    def _drosi(darbs):
        """Viena neveiksme nedrīkst apturēt mērīšanu: ieraksta kļūdu un turpina."""
        try:
            darbs()
        except Exception:
            logging.exception("Mērījums neizdevās")

    # ----- Mērījumi -----

    def atrais(self):
        """Viens ātrais mērījums: pievieno punktu vēsturei."""
        tagad = time.time()
        # monotonic() nekad nelec atpakaļ, arī ja lietotājs pagriež pulksteni
        pulkstenis = time.monotonic()
        cpu = metrics.procesors()
        atmina = metrics.atmina()
        skaititaji = metrics.skaititaji()

        atrumi = dict.fromkeys(skaititaji)  # visas vērtības sākumā ir None
        if self._ieprieks is not None:
            sekundes = pulkstenis - self._ieprieks_laiks
            # Pēc datora miega starp mērījumiem ir liela pauze. Vidējais ātrums
            # par visu pauzi neko nepasaka, tāpēc atstājam None
            if sekundes <= 5 * ATRAIS_INTERVALS:
                for lauks, vertiba in skaititaji.items():
                    atrumi[lauks] = atrums(self._ieprieks[lauks], vertiba, sekundes)
        self._ieprieks, self._ieprieks_laiks = skaititaji, pulkstenis

        punkts = {
            "t": round(tagad, 1),
            "cpu": cpu["percent"],
            "ram": atmina["ram"]["percent"],
            "swap": atmina["swap"]["percent"],
            **atrumi,
        }
        with self._sledzene:
            self._vesture.append(punkts)
            self._stavoklis.update(
                t=punkts["t"], cpu=cpu, **atmina, rates=atrumi, counters=skaititaji
            )
        self._krat_minuti(punkts)

    def procesi(self):
        rezultats = metrics.procesi()
        with self._sledzene:
            self._stavoklis["processes"] = rezultats

    def diski(self):
        rezultats = {"disks": metrics.diski(), "battery": metrics.baterija()}
        with self._sledzene:
            self._stavoklis.update(rezultats)

    def _krat_minuti(self, punkts):
        """Kad minūte beigusies, saglabā tās vidējās vērtības datubāzē."""
        if self.kratuve is None:
            return
        minute = int(punkts["t"] // 60) * 60
        if self._minutes_punkti and minute != self._minute:
            gatavie, self._minutes_punkti = self._minutes_punkti, []
            videjie = {
                lauks: videjais([p[lauks] for p in gatavie]) for lauks in metrics.LAUKI
            }
            self.kratuve.saglabat(self._minute, videjie)
        self._minute = minute
        self._minutes_punkti.append(punkts)

    # ----- Rezultātu nolasīšana (izmanto Flask maršruti) -----

    def stavoklis(self):
        """Pēdējais zināmais stāvoklis; tukša vārdnīca, ja mērījumu vēl nav."""
        with self._sledzene:
            return dict(self._stavoklis)

    def vesture(self):
        """Pēdējo 10 minūšu punkti, sākot ar vecāko."""
        with self._sledzene:
            return list(self._vesture)
