"""1. posms — funkcijas, kas NOSKAIDRO datora stāvokli.

Palaišana bez tīmekļa servera (izdrukā vienu mērījumu JSON formātā):
    python metrics.py

Katra funkcija atgriež parastas vārdnīcas un sarakstus ar "neapstrādātiem"
skaitļiem: baitiem, procentiem, sekundēm. Mērvienības (GiB, MiB/s) pievieno tikai
pārlūkā. Tā skaitļus var gan rādīt, gan saglabāt, gan salīdzināt.

Ja vērtību noskaidrot nevar, atgriežam None, nevis 0: nulle nozīmē
"izmērīts, un ir nulle", bet None - "nav zināms".
"""
import json
import platform
import subprocess
import sys
import time
from pathlib import Path

# psutil - vienīgā ārējā bibliotēka mērījumiem:  python -m pip install psutil
import psutil

# Viena vēstures punkta lauki. Šo sarakstu izmanto arī datubāze un CSV eksports,
# tāpēc jaunu mērījumu pietiek pievienot šeit un sampler.py funkcijā atrais().
LAUKI = ("cpu", "ram", "swap", "net_down", "net_up", "disk_read", "disk_write")

# Procesora slodzi procesiem dalām ar kodolu skaitu, lai 100 % būtu viss dators.
# "or 1" pasargā no dalīšanas ar None, ja kodolu skaitu neizdodas noteikt
KODOLU_SKAITS = psutil.cpu_count() or 1

# Pats šis Python process - lai panelis varētu parādīt, cik resursu patērē pats.
# Objektam jābūt vienam un tam pašam: tas atceras iepriekšējo mērījumu
PASREIZEJAIS_PROCESS = psutil.Process()

# Failu sistēmas, kas nav īsti diski (Linux pakotņu attēli, atmiņas diski u. c.)
NEISTI_DISKI = {"squashfs", "overlay", "tmpfs", "devtmpfs", "iso9660", "udf"}


# ---------- Informācija, kas programmas darbības laikā nemainās ----------


def procesora_nosaukums():
    """Atgriež procesora modeļa nosaukumu (kā system_info.py)."""
    try:
        if sys.platform == "win32":
            # winreg eksistē tikai Windows sistēmā, tāpēc importējam to šeit
            import winreg

            atslega = r"HARDWARE\DESCRIPTION\System\CentralProcessor\0"
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, atslega) as key:
                return winreg.QueryValueEx(key, "ProcessorNameString")[0].strip()
        if sys.platform == "darwin":
            komanda = ["sysctl", "-n", "machdep.cpu.brand_string"]
            return subprocess.check_output(komanda, text=True).strip()
        for rinda in Path("/proc/cpuinfo").read_text().splitlines():
            if rinda.startswith("model name"):
                return rinda.split(":", 1)[1].strip()
    except (OSError, subprocess.SubprocessError):
        pass
    return platform.processor() or None


def sistemas_nosaukums():
    """Atgriež operētājsistēmas nosaukumu, piemēram, "Windows 11 Professional"."""
    if sys.platform == "win32":
        versija = sys.getwindowsversion()
        laidiens = platform.release()
        # Windows 11 iekšēji joprojām ir versija 10.0; to atpazīst pēc būvējuma
        # numura. product_type 1 ir darbstacija (nevis serveris)
        if versija.product_type == 1 and versija.build >= 22000:
            laidiens = "11"
        return f"Windows {laidiens} {platform.win32_edition() or ''}".strip()
    if sys.platform == "darwin":
        return f"macOS {platform.mac_ver()[0]}"
    return f"{platform.system()} {platform.release()}"


def sistemas_info():
    """Informācija, ko pietiek noskaidrot vienreiz, programmai startējot."""
    return {
        "os": sistemas_nosaukums(),
        "os_version": platform.version(),
        "machine": platform.machine(),
        "cpu_model": procesora_nosaukums(),
        "cores_logical": psutil.cpu_count(),
        "cores_physical": psutil.cpu_count(logical=False),
        "ram_total": psutil.virtual_memory().total,
        # Laiks sekundēs kopš 1970. gada; darbības ilgumu izrēķina pārlūks
        "boot_time": psutil.boot_time(),
        "python": f"{platform.python_implementation()} {platform.python_version()}",
        "venv": sys.prefix != sys.base_prefix,
        # Šīs trīs vērtības var atklāt lietotāja vārdu, tāpēc lapa tās
        # sākumā paslēpj
        "hostname": platform.node(),
        "interpreter": sys.executable,
        "folder": str(Path(__file__).resolve().parent),
    }


# ---------- Ātrie mērījumi (ik pēc 2 sekundēm) ----------


def procesors():
    """Procesora noslodze procentos: kopā un katram loģiskajam kodolam.

    cpu_percent(interval=None) negaida, bet salīdzina ar IEPRIEKŠĒJO izsaukumu
    tajā pašā pavedienā. Tāpēc pats pirmais rezultāts vienmēr ir nederīgs 0.0.
    """
    kodoli = psutil.cpu_percent(interval=None, percpu=True)
    kopa = sum(kodoli) / len(kodoli) if kodoli else None
    try:
        frekvence = psutil.cpu_freq()
    except (AttributeError, OSError, RuntimeError, NotImplementedError):
        # Dažos Mac datoros un virtuālajās mašīnās psutil frekvenci nenolasa vai
        # šādas funkcijas tajā nemaz nav (AttributeError)
        frekvence = None
    return {
        "percent": kopa,
        "cores": kodoli,
        # "or None": dažas sistēmas nezināmu frekvenci atgriež kā 0
        "freq_mhz": (frekvence.current or None) if frekvence else None,
    }


def atmina():
    """Operatīvā atmiņa (RAM) un maiņvieta (swap / pagefile), baitos."""
    ram = psutil.virtual_memory()
    try:
        swap = psutil.swap_memory()
        maina = {"total": swap.total, "used": swap.used, "percent": swap.percent}
    except (OSError, RuntimeError):
        maina = {"total": None, "used": None, "percent": None}
    return {
        "ram": {
            "total": ram.total,
            # Aizņemts = viss, kas nav pieejams. Tā rēķina arī system_info.py
            "used": ram.total - ram.available,
            "available": ram.available,
            "percent": ram.percent,
        },
        "swap": maina,
    }


def ir_ists_tikls(nosaukums):
    """Vai tīkla saskarne jāskaita kopējā datu plūsmā?

    "Loopback" ir datora saruna pašam ar sevi (arī šis panelis!). Hyper-V un WSL
    "vEthernet" saskarņu dati iziet cauri arī īstajai tīkla kartei, tāpēc tos
    saskaitītu divreiz.
    """
    mazie = nosaukums.lower()
    return mazie not in ("lo", "lo0") and not mazie.startswith(
        ("loopback", "vethernet")
    )


def skaititaji():
    """Kopš datora ieslēgšanas pārsūtītie baiti: tīkls un disks.

    Tie ir skaitītāji, kas tikai aug. Ātrumu (baiti sekundē) aprēķina sampler.py,
    salīdzinot divus mērījumus.
    """
    saskarnes = psutil.net_io_counters(pernic=True) or {}
    istas = [s for nosaukums, s in saskarnes.items() if ir_ists_tikls(nosaukums)]
    disks = psutil.disk_io_counters()  # None, ja sistēma datus nesniedz
    return {
        "net_down": sum(s.bytes_recv for s in istas) if istas else None,
        "net_up": sum(s.bytes_sent for s in istas) if istas else None,
        "disk_read": disks.read_bytes if disks else None,
        "disk_write": disks.write_bytes if disks else None,
    }


# ---------- Lēnie mērījumi (ik pēc 5 un 30 sekundēm) ----------


def grupet_procesus(ieraksti, skaits=8):
    """Saskaita vienādi nosauktus procesus un atrod lielākos patērētājus.

    ieraksti - saraksts ar kortežiem (nosaukums, cpu procenti, RAM baiti).
    Pārlūkam vien mēdz būt desmitiem procesu, tāpēc tos rādām vienā rindā.
    """
    grupas = {}
    for nosaukums, cpu, ram in ieraksti:
        # setdefault() atgriež esošo grupu vai izveido jaunu, tukšu
        grupa = grupas.setdefault(
            nosaukums, {"name": nosaukums, "count": 0, "cpu": 0.0, "ram": 0}
        )
        grupa["count"] += 1
        grupa["cpu"] += cpu
        grupa["ram"] += ram
    visas = list(grupas.values())
    return {
        "by_cpu": sorted(visas, key=lambda g: g["cpu"], reverse=True)[:skaits],
        "by_ram": sorted(visas, key=lambda g: g["ram"], reverse=True)[:skaits],
    }


def procesi():
    """Aktīvākie procesi. Komandrindas nelasām: tajās mēdz būt paroles."""
    ieraksti = []
    # process_iter() starp izsaukumiem atceras procesus, tāpēc cpu_percent
    # parāda slodzi kopš iepriekšējās reizes. Ja procesam nav piekļuves tiesību,
    # attiecīgā vērtība ir None
    for process in psutil.process_iter(["name", "cpu_percent", "memory_info"]):
        # Windows process ar numuru 0 ir "System Idle Process": tā "slodze" ir
        # brīvais procesora laiks, tāpēc to neskaitām
        if process.pid == 0:
            continue
        dati = process.info
        atminas_dati = dati["memory_info"]
        ieraksti.append(
            (
                dati["name"] or "(nav zināms)",
                (dati["cpu_percent"] or 0.0) / KODOLU_SKAITS,
                atminas_dati.rss if atminas_dati else 0,
            )
        )
    rezultats = grupet_procesus(ieraksti)
    rezultats["total"] = len(ieraksti)
    # Paša paneļa patēriņš
    rezultats["self"] = {
        "cpu": PASREIZEJAIS_PROCESS.cpu_percent(interval=None) / KODOLU_SKAITS,
        "ram": PASREIZEJAIS_PROCESS.memory_info().rss,
    }
    return rezultats


def diski():
    """Īstie diski un to aizpildījums; sistēmas disks ir pirmais."""
    sistemas_disks = Path.home().anchor or "/"
    if sys.platform == "darwin":
        # macOS lietotāja dati glabājas atsevišķā sējumā
        sistemas_disks = "/System/Volumes/Data"
    vietas = [sistemas_disks]
    ierices = set()
    for sejums in psutil.disk_partitions(all=False):
        opcijas = sejums.opts.split(",")
        if (
            not sejums.fstype  # tukšs CD/DVD vai karšu lasītājs
            or sejums.fstype.lower() in NEISTI_DISKI
            or "cdrom" in opcijas
            or "remote" in opcijas  # atvienots tīkla disks var ilgi neatbildēt
            or sejums.device in ierices  # tas pats disks piemontēts vairākkārt
            or sejums.mountpoint.startswith(("/boot", "/System/Volumes"))
        ):
            continue
        ierices.add(sejums.device)
        if sejums.mountpoint not in (sistemas_disks, "/"):
            vietas.append(sejums.mountpoint)

    rezultats = []
    for vieta in vietas:
        try:
            lietojums = psutil.disk_usage(vieta)
        except OSError:
            continue  # disks tikko atvienots, bloķēts (BitLocker) vai nav pieejams
        rezultats.append(
            {
                "name": "/" if vieta == "/System/Volumes/Data" else vieta,
                "total": lietojums.total,
                "used": lietojums.used,
                "free": lietojums.free,
                "percent": lietojums.percent,
            }
        )
    return rezultats


def baterija():
    """Baterijas stāvoklis vai None, ja baterijas nav (galddators)."""
    # getattr() ar trešo parametru: dažās sistēmās psutil šīs funkcijas nav
    funkcija = getattr(psutil, "sensors_battery", None)
    try:
        dati = funkcija() if funkcija else None
    except (OSError, RuntimeError):
        dati = None
    if dati is None:
        return None
    # Īpašas negatīvas vērtības nozīmē "nav zināms" vai "pieslēgts tīklam"
    atlicis = dati.secsleft if dati.secsleft and dati.secsleft > 0 else None
    return {
        "percent": dati.percent,
        "plugged": dati.power_plugged,
        "seconds_left": None if dati.power_plugged else atlicis,
    }


def main():
    """Izdrukā vienu pilnu mērījumu."""
    # Ja izvadi novirza failā, vecāks Windows kodējums var nepazīt latviešu burtus
    sys.stdout.reconfigure(errors="replace")
    # Pirmais izsaukums tikai "palaiž hronometru", pēc sekundes nolasām rezultātu
    procesors()
    procesi()
    time.sleep(1)
    rezultats = {
        "info": sistemas_info(),
        "cpu": procesors(),
        **atmina(),
        "counters": skaititaji(),
        "processes": procesi(),
        "disks": diski(),
        "battery": baterija(),
    }
    print(json.dumps(rezultats, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
