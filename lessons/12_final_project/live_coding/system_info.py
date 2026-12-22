"""Izdrukā sistēmas laiku, Python versiju un datora pamatinformāciju.

Palaišana:
    python system_info.py          viens mērījums, rezultāts ekrānā
    python system_info.py --reizes 3 --intervals 2
                                   3 mērījumi ar 2 sekunžu intervālu
    python system_info.py --csv    pievieno jaunu rindu failam system_info.csv
                                   darba mapē; ekrānā neko nedrukā
    python system_info.py --csv --verbose
                                   saglabā failā un arī izdrukā ekrānā
    python system_info.py --help   parāda pieejamās opcijas
Darbību jebkurā brīdī var pārtraukt ar Ctrl+C.
Ārējas bibliotēkas nav vajadzīgas.

Kā lasīt šo failu:
    1. importi un konstantes;
    2. funkcijas, kas NOSKAIDRO informāciju (procesors, atmiņa, darbības laiks);
    3. savakt_datus(), kas visu informāciju saliek vienā sarakstā;
    4. funkcijas, kas datus izdrukā vai saglabā CSV failā;
    5. main() funkcija, kas visu saliek kopā.

Sāc lasīt ar main() faila beigās un pēc tam apskati funkcijas, ko tā izsauc.
Windows, macOS un Linux informāciju glabā atšķirīgi, tāpēc dažās vietās
ir atsevišķs kods katrai operētājsistēmai.
"""

# Visi šie moduļi ir Python standarta bibliotēkā - tie nav jāinstalē ar pip.

# argparse - nolasa komandrindas opcijas (piemēram, --csv)
import argparse

# csv - datu lasīšana un rakstīšana CSV formātā
import csv

# ctypes - ļauj no Python izsaukt operētājsistēmas funkcijas, kas rakstītas C valodā
import ctypes

# os - saskarne ar operētājsistēmu; šeit izmantojam procesora kodolu skaitam
import os

# platform - informācija par datoru, operētājsistēmu un Python versiju
import platform

# shutil - darbības ar failiem un diskiem; šeit izmantojam diska apjoma noteikšanai
import shutil

# subprocess - palaiž citas programmas un nolasa to izvadi
import subprocess

# sys - informācija par pašu Python interpretatoru
import sys

# time - darbības ar laiku; šeit izmantojam pauzei starp mērījumiem
import time

# No moduļa datetime importējam tikai klasi datetime (datums un laiks)
from datetime import datetime

# Path - ērts veids, kā strādāt ar failu un mapju ceļiem
from pathlib import Path

# Konstantes pieraksta ar LIELAJIEM burtiem - to vērtības programmā nemainām.

# Kortežs (tuple) ir kā saraksts, ko nevar mainīt.
# Secība ir svarīga: Python nedēļas dienas numurē no 0 (pirmdiena) līdz 6 (svētdiena).
NEDELAS_DIENAS = (
    "pirmdiena",
    "otrdiena",
    "trešdiena",
    "ceturtdiena",
    "piektdiena",
    "sestdiena",
    "svētdiena",
)

# Baitu skaits vienā gibibaitā (GiB). Operators ** nozīmē kāpināšanu:
# 1024**3 = 1024 * 1024 * 1024
GIB = 1024**3

# CSV faila nosaukums - viens un tas pats visām palaišanas reizēm
CSV_FAILS = "system_info.csv"
# Ko ierakstīt, ja vērtību neizdodas noskaidrot
NAV_ZINAMS = "neizdevās noteikt"


def procesora_nosaukums():
    """Atgriež procesora modeļa nosaukumu kā tekstu.

    Ja nosaukumu neizdodas nolasīt, atgriež platform.processor() rezultātu
    vai vārdu "nezināms".
    """
    # try bloks: ja tajā rodas kļūda, programma neapstājas, bet pāriet uz except
    try:
        # sys.platform: "win32" - Windows (arī 64 bitu), "darwin" - macOS
        if sys.platform == "win32":
            # winreg eksistē tikai Windows sistēmā, tāpēc importējam to tikai šeit
            import winreg

            # Windows reģistrs ir sistēmas iestatījumu datubāze.
            # r"..." ir "raw" teksts: \ zīme tajā netiek uztverta īpaši.
            atslega = r"HARDWARE\DESCRIPTION\System\CentralProcessor\0"
            # with automātiski aizver reģistra atslēgu, kad bloks beidzas
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, atslega) as key:
                # QueryValueEx atgriež (vērtība, tips); [0] paņem tikai vērtību,
                # strip() noņem liekās atstarpes teksta sākumā un beigās
                return winreg.QueryValueEx(key, "ProcessorNameString")[0].strip()
        if sys.platform == "darwin":
            # macOS: palaižam sistēmas komandu sysctl un nolasām tās atbildi.
            # Komandu un tās parametrus norāda kā sarakstu.
            komanda = ["sysctl", "-n", "machdep.cpu.brand_string"]
            # text=True - rezultātu saņemam kā tekstu (str), nevis baitus
            return subprocess.check_output(komanda, text=True).strip()
        # Linux: informācija par procesoru ir "virtuālā" failā /proc/cpuinfo.
        # splitlines() sadala faila saturu sarakstā pa rindām.
        for rinda in Path("/proc/cpuinfo").read_text().splitlines():
            # Meklējam rindu, piemēram: "model name : Intel(R) Core(TM) ..."
            if rinda.startswith("model name"):
                # split(":", 1) sadala pie pirmā kola divās daļās;
                # [1] ir otrā daļa, t.i., teksts aiz kola
                return rinda.split(":", 1)[1].strip()
    except (OSError, subprocess.SubprocessError):
        # OSError - nevar atvērt failu vai reģistru, vai komanda nav atrasta;
        # SubprocessError - palaistā komanda beidzās ar kļūdu.
        # pass nozīmē "neko nedarīt" - turpinām ar nākamo rindu aiz except
        pass
    # Rezerves variants. Operators "or": ja pirmais teksts ir tukšs,
    # tiek atgriezts otrais.
    return platform.processor() or "nezināms"


class WindowsAtmina(ctypes.Structure):
    """Windows MEMORYSTATUSEX struktūra - "veidlapa" atmiņas datiem.

    Mēs izveidojam tukšu veidlapu, un Windows funkcija to aizpilda.
    Iesācējam šo klasi nav jāsaprot detaļās: lauku nosaukumus, tipus un secību
    nosaka Windows dokumentācija, tāpēc tos nedrīkst mainīt.
    """

    # Katrs lauks ir pāris (nosaukums, datu tips C valodā):
    # c_ulong - 32 bitu, c_ulonglong - 64 bitu vesels skaitlis bez zīmes.
    # Mums noderīgie lauki: ullTotalPhys (RAM kopā) un ullAvailPhys (pieejamā RAM).
    _fields_ = [
        ("dwLength", ctypes.c_ulong),
        ("dwMemoryLoad", ctypes.c_ulong),
        ("ullTotalPhys", ctypes.c_ulonglong),
        ("ullAvailPhys", ctypes.c_ulonglong),
        ("ullTotalPageFile", ctypes.c_ulonglong),
        ("ullAvailPageFile", ctypes.c_ulonglong),
        ("ullTotalVirtual", ctypes.c_ulonglong),
        ("ullAvailVirtual", ctypes.c_ulonglong),
        ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
    ]


def atminas_apjoms():
    """Atgriež operatīvās atmiņas (RAM) apjomu baitos.

    Rezultāts ir pāris (kopā, pieejams). macOS gadījumā "pieejams" ir None.
    Ja atmiņu neizdodas noteikt vispār, funkcija atgriež None.
    """
    try:
        if sys.platform == "win32":
            # Izveidojam tukšu "veidlapu" (klases WindowsAtmina objektu)
            stavoklis = WindowsAtmina()
            # Windows prasa, lai pirms izsaukuma ierakstām veidlapas izmēru baitos
            stavoklis.dwLength = ctypes.sizeof(stavoklis)
            # kernel32 ir Windows sistēmas bibliotēka. byref() nodod funkcijai
            # atsauci uz objektu, lai tā var ierakstīt datus mūsu veidlapā.
            # Ja funkcija atgriež 0 (aplami), dati nav iegūti.
            if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(stavoklis)):
                return None
            # Divas vērtības, atdalītas ar komatu, veido kortežu (tuple)
            return stavoklis.ullTotalPhys, stavoklis.ullAvailPhys
        if sys.platform == "darwin":
            # macOS standarta bibliotēkā nav vienkārša veida, kā noteikt brīvo RAM
            kopa = subprocess.check_output(["sysctl", "-n", "hw.memsize"], text=True)
            # int() pārvērš tekstu par veselu skaitli
            return int(kopa), None
        # Linux: failā /proc/meminfo ir rindas, piemēram, "MemTotal:  16318412 kB".
        # Tās visas saliekam vārdnīcā: {"MemTotal": baiti, ...}
        vertibas = {}
        for rinda in Path("/proc/meminfo").read_text().splitlines():
            # Divas split() daļas uzreiz ieliekam divos mainīgajos
            nosaukums, vertiba = rinda.split(":", 1)
            # split() bez parametriem sadala pie atstarpēm; [0] ir skaitlis.
            # Reizinām ar 1024, lai kilobaitus pārvērstu baitos.
            vertibas[nosaukums] = int(vertiba.split()[0]) * 1024
        return vertibas["MemTotal"], vertibas["MemAvailable"]
    except (OSError, subprocess.SubprocessError, KeyError, ValueError):
        # KeyError - vārdnīcā nav vajadzīgās atslēgas;
        # ValueError - tekstu nevar pārvērst par skaitli
        return None


def darbibas_laiks():
    """Atgriež, cik sekundes dators darbojas kopš ieslēgšanas, vai None.

    Windows ar ieslēgtu "ātro startēšanu" (Fast Startup) skaitītāju pēc datora
    izslēgšanas var neatiestatīt - tas notiek pēc pārstartēšanas (Restart).
    """
    if sys.platform == "win32":
        # Saglabājam mainīgajā pašu funkciju (bez iekavām - vēl neizsaucam)
        tick_count = ctypes.windll.kernel32.GetTickCount64
        # Norādām, ka funkcija atgriež lielu (64 bitu) skaitli,
        # citādi ctypes to varētu nolasīt nepareizi
        tick_count.restype = ctypes.c_ulonglong
        # Tagad izsaucam. Rezultāts ir milisekundēs, tāpēc dalām ar 1000
        return tick_count() / 1000
    try:
        # Linux: faila /proc/uptime pirmais skaitlis ir darbības laiks sekundēs.
        # float() pārvērš tekstu par decimālskaitli.
        return float(Path("/proc/uptime").read_text().split()[0])
    except OSError:
        # Piemēram, macOS šāda faila nav
        return None


def virsraksts(teksts):
    """Izdrukā sadaļas virsrakstu, piemēram: === Laiks ==="""
    # f-virkne (f"..."): {teksts} vietā tiek ielikta mainīgā vērtība.
    # \n nozīmē jaunu rindu - pirms virsraksta paliek tukša rinda.
    print(f"\n=== {teksts} ===")


def rinda(nosaukums, vertiba):
    """Izdrukā vienu rindu formā "Nosaukums:    vērtība" """
    # Figūriekavās aiz kola ir formatēšanas norāde. :<22 nozīmē:
    #   <  - līdzināt tekstu pa kreisi,
    #   22 - aizņemt vismaz 22 simbolus (trūkstošo aizpilda ar atstarpēm).
    # Tāpēc visas vērtības sākas vienā kolonnā, lai arī nosaukumi ir dažāda garuma.
    # nosaukums + ':' vispirms pievieno kolu, un tikai tad tekstu papildina.
    print(f"{nosaukums + ':':<22}{vertiba}")


def savakt_datus(tagad):
    """Savāc visu informāciju un atgriež to kā sarakstu.

    Katrs saraksta elements ir kortežs (sadaļa, nosaukums, vērtība).
    Šo pašu sarakstu izmanto gan izdrukai ekrānā, gan CSV failam.
    """
    # Tukšs saraksts, kuram ar append() pa vienai pievienojam rindas.
    # Dubultās iekavas: ārējās pieder append(), iekšējās veido kortežu.
    dati = []

    # ----- Laiks -----
    # strftime() noformē datumu kā tekstu: %Y gads, %m mēnesis, %d diena,
    # %H stundas, %M minūtes, %S sekundes
    dati.append(("Laiks", "Datums un laiks", tagad.strftime("%Y-%m-%d %H:%M:%S")))
    # weekday() atgriež skaitli 0-6, ko izmantojam kā indeksu kortežā
    dati.append(("Laiks", "Nedēļas diena", NEDELAS_DIENAS[tagad.weekday()]))
    # tzname() - laika joslas nosaukums; %z - nobīde no UTC, piemēram, +0200.
    # f-virknes iekšpusē lietojam vienpēdiņas ', jo ārpusē jau ir dubultpēdiņas "
    josla = f"{tagad.tzname()} (UTC{tagad.strftime('%z')})"
    dati.append(("Laiks", "Laika josla", josla))
    sekundes = darbibas_laiks()
    # Rindu pievienojam vienmēr, lai CSV failā kolonnu skaits nemainītos
    ilgums = NAV_ZINAMS
    if sekundes is not None:
        # divmod(a, b) atgriež uzreiz divus skaitļus: dalījuma veselo daļu un
        # atlikumu. Vienā diennaktī ir 86400 sekundes, stundā - 3600.
        dienas, atlikums = divmod(int(sekundes), 86400)
        stundas, atlikums = divmod(atlikums, 3600)
        # // ir veselo skaitļu dalīšana (atmet daļu aiz komata)
        ilgums = f"{dienas} d {stundas} h {atlikums // 60} min"
    dati.append(("Laiks", "Dators darbojas", ilgums))

    # ----- Python -----
    dati.append(("Python", "Versija", platform.python_version()))
    # Implementācija parasti ir CPython (standarta Python no python.org)
    dati.append(("Python", "Implementācija", platform.python_implementation()))
    # Pilns ceļš līdz python programmai, kas izpilda šo skriptu
    dati.append(("Python", "Interpretators", sys.executable))
    # Virtuālajā vidē (venv) šie divi ceļi atšķiras.
    # Pieraksts "A if nosacījums else B" izvēlas vienu no divām vērtībām.
    vide = "jā" if sys.prefix != sys.base_prefix else "nē"
    dati.append(("Python", "Virtuālā vide", vide))
    # cwd = current working directory - mape, no kuras palaists skripts
    dati.append(("Python", "Darba mape", Path.cwd()))

    # ----- Sistēma -----
    # node() - datora nosaukums tīklā
    dati.append(("Sistēma", "Datora nosaukums", platform.node()))
    # system() - piemēram, Windows, Linux vai Darwin (macOS); release() - laidiens
    sistema = f"{platform.system()} {platform.release()}"
    dati.append(("Sistēma", "Operētājsistēma", sistema))
    # version() - precīzāka operētājsistēmas versija
    dati.append(("Sistēma", "OS versija", platform.version()))
    # machine() - procesora arhitektūra, piemēram, AMD64 vai arm64
    dati.append(("Sistēma", "Arhitektūra", platform.machine()))

    # ----- Procesors -----
    dati.append(("Procesors", "Modelis", procesora_nosaukums()))
    # Loģisko kodolu var būt vairāk nekā fizisko (piemēram, Hyper-Threading dēļ)
    dati.append(("Procesors", "Loģiskie kodoli", os.cpu_count()))

    # ----- Atmiņa -----
    # Sākumā pieņemam, ka neko nezinām, un aizstājam to, ko izdodas noskaidrot
    ram_kopa = ram_aiznemts = ram_pieejams = NAV_ZINAMS
    atmina = atminas_apjoms()
    if atmina is not None:
        # "Izpakojam" kortežu divos mainīgajos
        kopa, pieejams = atmina
        # :.1f - rādīt skaitli ar vienu ciparu aiz komata
        ram_kopa = f"{kopa / GIB:.1f} GiB"
        if pieejams is not None:
            aiznemts = kopa - pieejams
            # :.0% - reizina ar 100, noapaļo līdz veselam un pievieno % zīmi
            ram_aiznemts = f"{aiznemts / GIB:.1f} GiB ({aiznemts / kopa:.0%})"
            ram_pieejams = f"{pieejams / GIB:.1f} GiB"
    dati.append(("Atmiņa (RAM)", "Kopā", ram_kopa))
    dati.append(("Atmiņa (RAM)", "Aizņemts", ram_aiznemts))
    dati.append(("Atmiņa (RAM)", "Pieejams", ram_pieejams))

    # ----- Disks -----
    # Disks, uz kura atrodas darba mape: anchor ir ceļa sākums
    # (Windows, piemēram, C:\, bet Linux un macOS - /)
    disks = Path.cwd().anchor
    # disk_usage() atgriež objektu ar trim vērtībām baitos: total, used, free
    lietojums = shutil.disk_usage(disks)
    # Diska burts ir vērtība, nevis sadaļas nosaukuma daļa, lai CSV kolonnas
    # nemainītos, ja skriptu palaiž no cita diska
    dati.append(("Disks", "Sakne", disks))
    dati.append(("Disks", "Kopā", f"{lietojums.total / GIB:.1f} GiB"))
    procenti = lietojums.used / lietojums.total
    teksts = f"{lietojums.used / GIB:.1f} GiB ({procenti:.0%})"
    dati.append(("Disks", "Aizņemts", teksts))
    dati.append(("Disks", "Brīvs", f"{lietojums.free / GIB:.1f} GiB"))

    return dati


def izdrukat_datus(dati):
    """Izdrukā savāktos datus ekrānā, sagrupētus pa sadaļām."""
    pedeja_sadala = None
    # Katru kortežu uzreiz "izpakojam" trīs mainīgajos
    for sadala, nosaukums, vertiba in dati:
        # Virsrakstu drukājam tikai tad, kad sākas jauna sadaļa
        if sadala != pedeja_sadala:
            virsraksts(sadala)
            pedeja_sadala = sadala
        rinda(nosaukums, vertiba)


def saglabat_csv(dati, cels=None):
    """Pievieno datus kā vienu jaunu rindu CSV failā un atgriež faila ceļu.

    Ja cels nav norādīts, raksta failā CSV_FAILS darba mapē.

    Formāts ir transponēts: katra informācijas vienība ir sava kolonna
    ("sadaļa: nosaukums"), un katra skripta palaišana ir viena rinda.
    Ja failā ir citas kolonnas, rodas ValueError un fails netiek mainīts.
    """
    # Ar operatoru / Path objektā pievieno faila nosaukumu mapes ceļam
    cels = cels or Path.cwd() / CSV_FAILS
    # Saraksta izveide vienā rindā (list comprehension): no katra korteža
    # paņemam vajadzīgās daļas. _ nozīmē "šī vērtība mums nav vajadzīga".
    kolonnas = [f"{sadala}: {nosaukums}" for sadala, nosaukums, _ in dati]
    vertibas = [vertiba for _, _, vertiba in dati]

    # Galvene jāraksta tikai tad, ja faila vēl nav vai tas ir tukšs
    jauns_fails = not cels.exists() or cels.stat().st_size == 0
    if not jauns_fails:
        # Nolasām esošā faila pirmo rindu un salīdzinām ar mūsu kolonnām,
        # lai vērtības nenonāktu nepareizajās kolonnās
        with cels.open(newline="", encoding="utf-8-sig") as fails:
            esosas_kolonnas = next(csv.reader(fails))
        if esosas_kolonnas != kolonnas:
            raise ValueError(
                f"failā {cels} ir citas kolonnas. Pārsauciet vai izdzēsiet to."
            )

    # "a" (append) - pievienot faila beigās, saglabājot esošo saturu;
    # newline="" - prasa csv modulis, citādi Windows var rasties tukšas rindas;
    # utf-8-sig - lai arī Excel pareizi parāda latviešu burtus
    with cels.open("a", newline="", encoding="utf-8-sig") as fails:
        rakstitajs = csv.writer(fails)
        if jauns_fails:
            rakstitajs.writerow(kolonnas)
        rakstitajs.writerow(vertibas)
    return cels


def nolasit_argumentus():
    """Nolasa komandrindā norādītās opcijas."""
    # ArgumentParser automātiski izveido arī --help opciju
    parseris = argparse.ArgumentParser(
        description="Parāda sistēmas laiku, Python versiju un datora informāciju."
    )
    # action="store_true": ja --csv ir norādīts, vērtība ir True, citādi False
    parseris.add_argument(
        "--csv",
        action="store_true",
        help=f"pievienot datus kā jaunu rindu failā {CSV_FAILS}",
    )
    parseris.add_argument(
        "--verbose",
        action="store_true",
        help="kopā ar --csv arī izdrukāt datus ekrānā",
    )
    # type=int - argparse pats pārvērš tekstu par veselu skaitli un parāda
    # kļūdu, ja tas nav iespējams. default - vērtība, ja opcija nav norādīta.
    # %(default)s palīdzības tekstā tiek aizstāts ar noklusējuma vērtību.
    parseris.add_argument(
        "--reizes",
        type=int,
        default=1,
        help="cik reizes savākt datus (noklusējums: %(default)s)",
    )
    # type=float - atļauj arī daļskaitļus, piemēram, 0.5
    parseris.add_argument(
        "--intervals",
        type=float,
        default=5,
        help="pauze sekundēs starp mērījumiem (noklusējums: %(default)s)",
    )
    argumenti = parseris.parse_args()

    # parseris.error() parāda kļūdas ziņojumu un beidz programmu
    if argumenti.reizes < 1:
        parseris.error("--reizes jābūt vismaz 1")
    # float("inf") ir bezgalība; šis nosacījums noraida arī negatīvus skaitļus
    if not 0 <= argumenti.intervals < float("inf"):
        parseris.error("--intervals jābūt 0 vai lielākam skaitlim")
    return argumenti


def merijums(saglabat, radit):
    """Vienu reizi savāc datus un pēc vajadzības tos izdrukā un saglabā.

    saglabat - vai pievienot datus CSV failam;
    radit - vai drukāt datus ekrānā.
    """
    # now() - pašreizējais datums un laiks;
    # astimezone() pievieno informāciju par datora laika joslu
    tagad = datetime.now().astimezone()

    dati = savakt_datus(tagad)
    if radit:
        izdrukat_datus(dati)

    # saglabat ir True tikai tad, ja komandrindā norādīts --csv
    if saglabat:
        try:
            cels = saglabat_csv(dati)
        except (OSError, ValueError) as kluda:
            # OSError - piemēram, fails ir atvērts Excel un nav ierakstāms;
            # ValueError - failā ir citas kolonnas vai cits kodējums.
            # sys.exit() parāda ziņojumu un beidz programmu ar kļūdas kodu.
            # Kļūdas parādām vienmēr, arī bez --verbose
            sys.exit(f"Neizdevās saglabāt CSV failu: {kluda}")
        if radit:
            print(f"\nDati pievienoti: {cels}")


def main():
    """Galvenā funkcija: atkārto mērījumu norādīto reižu skaitu."""
    argumenti = nolasit_argumentus()
    # Ekrānā drukājam, ja norādīts --verbose vai ja netiek saglabāts CSV failā
    radit = argumenti.verbose or not argumenti.csv

    try:
        # range(1, n + 1) dod skaitļus 1, 2, ..., n (pēdējo robežu neieskaita)
        for numurs in range(1, argumenti.reizes + 1):
            # Mērījuma numurs ir vajadzīgs tikai tad, ja to ir vairāki
            if radit and argumenti.reizes > 1:
                print(f"\n########## Mērījums {numurs} no {argumenti.reizes} ##########")
            merijums(argumenti.csv, radit)
            # Pēc pēdējā mērījuma vairs nav jāgaida
            if numurs < argumenti.reizes:
                # sleep() aptur programmu uz norādīto sekunžu skaitu
                time.sleep(argumenti.intervals)
    except KeyboardInterrupt:
        # KeyboardInterrupt rodas, kad lietotājs nospiež Ctrl+C
        sys.exit("\nPārtraukts.")


# Šis nosacījums ir patiess, ja failu palaiž tieši (python system_info.py).
# Ja failu importē citā programmā, main() automātiski netiek izsaukta.
if __name__ == "__main__":
    main()
