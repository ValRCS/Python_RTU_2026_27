"""Izdrukā sistēmas laiku, Python versiju un datora pamatinformāciju.

Palaišana:  python system_info.py
Ārējas bibliotēkas nav vajadzīgas.

Kā lasīt šo failu:
    1. importi un konstantes;
    2. funkcijas, kas NOSKAIDRO informāciju (procesors, atmiņa, darbības laiks);
    3. funkcijas, kas noformē izvadi (virsraksts, rinda);
    4. main() funkcija, kas visu saliek kopā.

Sāc lasīt ar main() faila beigās un pēc tam apskati funkcijas, ko tā izsauc.
Windows, macOS un Linux informāciju glabā atšķirīgi, tāpēc dažās vietās
ir atsevišķs kods katrai operētājsistēmai.
"""

# Visi šie moduļi ir Python standarta bibliotēkā - tie nav jāinstalē ar pip.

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


def main():
    """Galvenā funkcija: savāc informāciju un izdrukā to pa sadaļām."""
    # now() - pašreizējais datums un laiks;
    # astimezone() pievieno informāciju par datora laika joslu
    tagad = datetime.now().astimezone()

    # ----- Laiks -----
    virsraksts("Laiks")
    # strftime() noformē datumu kā tekstu: %Y gads, %m mēnesis, %d diena,
    # %H stundas, %M minūtes, %S sekundes
    rinda("Datums un laiks", tagad.strftime("%Y-%m-%d %H:%M:%S"))
    # weekday() atgriež skaitli 0-6, ko izmantojam kā indeksu kortežā
    rinda("Nedēļas diena", NEDELAS_DIENAS[tagad.weekday()])
    # tzname() - laika joslas nosaukums; %z - nobīde no UTC, piemēram, +0200.
    # f-virknes iekšpusē lietojam vienpēdiņas ', jo ārpusē jau ir dubultpēdiņas "
    rinda("Laika josla", f"{tagad.tzname()} (UTC{tagad.strftime('%z')})")
    sekundes = darbibas_laiks()
    # Rindu drukājam tikai tad, ja darbības laiku izdevās noskaidrot
    if sekundes is not None:
        # divmod(a, b) atgriež uzreiz divus skaitļus: dalījuma veselo daļu un
        # atlikumu. Vienā diennaktī ir 86400 sekundes, stundā - 3600.
        dienas, atlikums = divmod(int(sekundes), 86400)
        stundas, atlikums = divmod(atlikums, 3600)
        # // ir veselo skaitļu dalīšana (atmet daļu aiz komata)
        rinda("Dators darbojas", f"{dienas} d {stundas} h {atlikums // 60} min")

    # ----- Python -----
    virsraksts("Python")
    rinda("Versija", platform.python_version())
    # Implementācija parasti ir CPython (standarta Python no python.org)
    rinda("Implementācija", platform.python_implementation())
    # Pilns ceļš līdz python programmai, kas izpilda šo skriptu
    rinda("Interpretators", sys.executable)
    # Virtuālajā vidē (venv) šie divi ceļi atšķiras.
    # Pieraksts "A if nosacījums else B" izvēlas vienu no divām vērtībām.
    rinda("Virtuālā vide", "jā" if sys.prefix != sys.base_prefix else "nē")
    # cwd = current working directory - mape, no kuras palaists skripts
    rinda("Darba mape", Path.cwd())

    # ----- Sistēma -----
    virsraksts("Sistēma")
    # node() - datora nosaukums tīklā
    rinda("Datora nosaukums", platform.node())
    # system() - piemēram, Windows, Linux vai Darwin (macOS); release() - laidiens
    rinda("Operētājsistēma", f"{platform.system()} {platform.release()}")
    # version() - precīzāka operētājsistēmas versija
    rinda("OS versija", platform.version())
    # machine() - procesora arhitektūra, piemēram, AMD64 vai arm64
    rinda("Arhitektūra", platform.machine())

    # ----- Procesors -----
    virsraksts("Procesors")
    rinda("Modelis", procesora_nosaukums())
    # Loģisko kodolu var būt vairāk nekā fizisko (piemēram, Hyper-Threading dēļ)
    rinda("Loģiskie kodoli", os.cpu_count())

    # ----- Atmiņa -----
    virsraksts("Atmiņa (RAM)")
    atmina = atminas_apjoms()
    if atmina is None:
        rinda("Kopā", "neizdevās noteikt")
    else:
        # "Izpakojam" kortežu divos mainīgajos
        kopa, pieejams = atmina
        # :.1f - rādīt skaitli ar vienu ciparu aiz komata
        rinda("Kopā", f"{kopa / GIB:.1f} GiB")
        if pieejams is not None:
            aiznemts = kopa - pieejams
            # :.0% - reizina ar 100, noapaļo līdz veselam un pievieno % zīmi
            rinda("Aizņemts", f"{aiznemts / GIB:.1f} GiB ({aiznemts / kopa:.0%})")
            rinda("Pieejams", f"{pieejams / GIB:.1f} GiB")

    # ----- Disks -----
    # Disks, uz kura atrodas darba mape: anchor ir ceļa sākums
    # (Windows, piemēram, C:\, bet Linux un macOS - /)
    disks = Path.cwd().anchor
    # disk_usage() atgriež objektu ar trim vērtībām baitos: total, used, free
    lietojums = shutil.disk_usage(disks)
    virsraksts(f"Disks {disks}")
    rinda("Kopā", f"{lietojums.total / GIB:.1f} GiB")
    # Garu funkcijas izsaukumu drīkst sadalīt vairākās rindās iekavu iekšpusē
    rinda(
        "Aizņemts",
        f"{lietojums.used / GIB:.1f} GiB ({lietojums.used / lietojums.total:.0%})",
    )
    rinda("Brīvs", f"{lietojums.free / GIB:.1f} GiB")


# Šis nosacījums ir patiess, ja failu palaiž tieši (python system_info.py).
# Ja failu importē citā programmā, main() automātiski netiek izsaukta.
if __name__ == "__main__":
    main()
