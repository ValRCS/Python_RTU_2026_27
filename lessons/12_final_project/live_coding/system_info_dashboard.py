"""Parāda system_info.py saglabātos CSV datus vienā logā.

Palaišana:
    python system_info_dashboard.py            nolasa system_info.csv darba mapē
    python system_info_dashboard.py cits.csv   nolasa norādīto failu
Loga apskatei ārējas bibliotēkas nav vajadzīgas. Tikai pogas "Saglabāt PNG" un
"Saglabāt PDF" izmanto bibliotēku Pillow:  python -m pip install pillow

Datus vispirms izveido ar:  python system_info.py --csv
Failu nolasa vienreiz. Lai redzētu jaunus mērījumus, palaid skriptu vēlreiz.

Logā redzams:
    1. galvene - datora nosaukums, mērījumu skaits un periods;
    2. trīs kartītes - RAM, disks un darbības laiks (pēdējais mērījums);
    3. grafiks - aizņemtā RAM visos mērījumos;
    4. tabula - pārējā informācija (pēdējais mērījums).

Sāc lasīt ar main() faila beigās.
"""

# argparse - nolasa komandrindas parametrus (šeit - CSV faila ceļu)
import argparse

# csv - datu lasīšana CSV formātā
import csv

# sys - sys.exit() programmas beigšanai un sys.platform operētājsistēmas noteikšanai
import sys

# tkinter - Python standarta bibliotēka logiem un grafikai; saīsinām par tk
import tkinter as tk

# datetime - pašreizējais laiks, ko pievienojam saglabātā faila nosaukumam
from datetime import datetime

# Path - ērts veids, kā strādāt ar failu ceļiem
from pathlib import Path

# messagebox - nelieli uznirstoši ziņojumu logi
from tkinter import messagebox

# Faila nosaukumu ņemam no system_info.py, lai tas būtu definēts tikai vienā vietā.
# Abiem skriptiem jāatrodas vienā mapē.
from system_info import CSV_FAILS

# CSV kolonnu nosaukumi, kurus izmantojam kartītēs un grafikā
LAIKS = "Laiks: Datums un laiks"
DARBOJAS = "Laiks: Dators darbojas"
DATORS = "Sistēma: Datora nosaukums"
RAM_KOPA = "Atmiņa (RAM): Kopā"
RAM_AIZNEMTS = "Atmiņa (RAM): Aizņemts"
DISKS_SAKNE = "Disks: Sakne"
DISKS_KOPA = "Disks: Kopā"
DISKS_AIZNEMTS = "Disks: Aizņemts"

# Tabulas saturs: pāri (ko rādīt ekrānā, CSV kolonnas nosaukums)
TABULA_KREISA = (
    ("Procesors", "Procesors: Modelis"),
    ("Loģiskie kodoli", "Procesors: Loģiskie kodoli"),
    ("Operētājsistēma", "Sistēma: Operētājsistēma"),
    ("OS versija", "Sistēma: OS versija"),
    ("Arhitektūra", "Sistēma: Arhitektūra"),
)
TABULA_LABA = (
    ("Python versija", "Python: Versija"),
    ("Implementācija", "Python: Implementācija"),
    ("Virtuālā vide", "Python: Virtuālā vide"),
    ("Nedēļas diena", "Laiks: Nedēļas diena"),
    ("Laika josla", "Laiks: Laika josla"),
)
# Garie ceļi aizņem visu loga platumu
TABULA_PLATA = (
    ("Interpretators", "Python: Interpretators"),
    ("Darba mape", "Python: Darba mape"),
)

# Krāsas pieraksta kā "#RRGGBB" (sarkanā, zaļā, zilā daļa)
FONS = "#f2f4f7"
KARTITE = "#ffffff"
TEKSTS = "#1f2937"
PELEKS = "#6b7280"
LINIJA = "#e5e7eb"
ZILS = "#2563eb"
ZILS_TUMSS = "#1d4ed8"
ZALS = "#16a34a"
ORANZS = "#d97706"
SARKANS = "#dc2626"

# Fontus pieraksta kā (nosaukums, izmērs, stils)
FONTS = ("Segoe UI", 10)
FONTS_MAZS = ("Segoe UI", 9)
FONTS_TREKNS = ("Segoe UI", 11, "bold")
FONTS_LIELS = ("Segoe UI", 22, "bold")


def nolasit_datus(cels):
    """Nolasa CSV failu un atgriež sarakstu ar vārdnīcām (viena katrai rindai).

    Ja failā nav derīgu datu, rodas ValueError ar paskaidrojumu.
    """
    # utf-8-sig noņem faila sākumā esošo BOM zīmi, ko pievieno system_info.py
    with cels.open(newline="", encoding="utf-8-sig") as fails:
        # DictReader katru rindu pārvērš vārdnīcā: {kolonnas nosaukums: vērtība}
        lasitajs = csv.DictReader(fails)
        rindas = list(lasitajs)
        kolonnas = lasitajs.fieldnames or []

    # Pilnīgi tukšā failā nav pat kolonnu nosaukumu
    if not kolonnas:
        raise ValueError("fails ir tukšs")

    # Savācam visas kolonnas, kas mums vajadzīgas
    vajadzigas = [
        LAIKS,
        DARBOJAS,
        DATORS,
        RAM_KOPA,
        RAM_AIZNEMTS,
        DISKS_SAKNE,
        DISKS_KOPA,
        DISKS_AIZNEMTS,
    ]
    # Zvaigznīte * "izber" viena korteža elementus citā virknē
    for _, kolonna in (*TABULA_KREISA, *TABULA_LABA, *TABULA_PLATA):
        vajadzigas.append(kolonna)

    trukst = [kolonna for kolonna in vajadzigas if kolonna not in kolonnas]
    if trukst:
        # join() saliek saraksta elementus vienā tekstā, atdalot ar komatu
        raise ValueError(f"trūkst kolonnu: {', '.join(trukst)}")
    if not rindas:
        raise ValueError("failā nav neviena mērījuma")
    return rindas


def skaitlis(teksts):
    """Paņem skaitli no teksta sākuma: "14.6 GiB (46%)" -> 14.6

    Ja skaitļa nav (piemēram, "neizdevās noteikt"), atgriež None.
    """
    try:
        # split() sadala tekstu pie atstarpēm, [0] ir pirmā daļa
        return float(teksts.split()[0])
    except (AttributeError, IndexError, ValueError):
        # AttributeError - vērtības nav (None); IndexError - teksts ir tukšs;
        # ValueError - pirmā daļa nav skaitlis
        return None


def ass_robezas(vertibas, min_diapazons=2.0):
    """Atgriež grafika Y ass apakšējo un augšējo robežu.

    Diapazons ir vismaz min_diapazons, lai sīkas svārstības grafikā
    neizskatītos kā lieli lēcieni.
    """
    mazaka = min(vertibas)
    lielaka = max(vertibas)
    vidus = (mazaka + lielaka) / 2
    # Puse no ass augstuma; reizinātājs 0.6 atstāj nedaudz brīvas vietas
    puse = max((lielaka - mazaka) * 0.6, min_diapazons / 2)
    # Atmiņas apjoms nevar būt negatīvs
    apaksa = max(0, vidus - puse)
    return apaksa, apaksa + 2 * puse


def izveidot_kartiti(vecaks, kolonna, virsraksts, vertiba, paskaidrojums, dala=None):
    """Izveido vienu kartīti; dala (0..1) pievieno aizpildījuma joslu."""
    # Frame ir taisnstūra konteiners, kurā ievieto citus elementus
    kartite = tk.Frame(vecaks, bg=KARTITE, padx=14, pady=10)
    # grid() izvieto elementus tabulā pēc rindas (row) un kolonnas (column);
    # sticky="nsew" izstiepj elementu uz visām pusēm (north, south, east, west)
    kartite.grid(row=0, column=kolonna, sticky="nsew", padx=5)

    # Label ir teksta elements; anchor="w" līdzina pa kreisi.
    # pack() liek elementus citu zem cita; fill="x" izstiepj visā platumā
    tk.Label(
        kartite, text=virsraksts, font=FONTS_TREKNS, bg=KARTITE, fg=PELEKS, anchor="w"
    ).pack(fill="x")
    tk.Label(
        kartite, text=vertiba, font=FONTS_LIELS, bg=KARTITE, fg=TEKSTS, anchor="w"
    ).pack(fill="x")

    if dala is not None:
        # Krāsa brīdina, ja resurss ir gandrīz pilns
        if dala < 0.7:
            krasa = ZALS
        elif dala < 0.9:
            krasa = ORANZS
        else:
            krasa = SARKANS
        josla = tk.Canvas(
            kartite, width=100, height=10, bg=LINIJA, highlightthickness=0
        )
        josla.pack(fill="x", pady=4)
        # place() ar relwidth aizņem norādīto daļu no joslas platuma,
        # arī tad, ja loga izmēru maina
        tk.Frame(josla, bg=krasa).place(relwidth=dala, relheight=1)

    tk.Label(
        kartite, text=paskaidrojums, font=FONTS, bg=KARTITE, fg=PELEKS, anchor="w"
    ).pack(fill="x")


def resursa_kartite(vecaks, kolonna, nosaukums, aiznemts_teksts, kopa_teksts):
    """Kartīte resursam, kam ir aizņemtais un kopējais apjoms (RAM, disks)."""
    aiznemts = skaitlis(aiznemts_teksts)
    kopa = skaitlis(kopa_teksts)
    # "not kopa" ir patiess gan None, gan 0 gadījumā (ar 0 dalīt nedrīkst)
    if aiznemts is None or not kopa:
        izveidot_kartiti(vecaks, kolonna, nosaukums, "—", "neizdevās noteikt")
        return
    dala = aiznemts / kopa
    paskaidrojums = f"aizņemti {aiznemts:.1f} no {kopa:.1f} GiB"
    izveidot_kartiti(vecaks, kolonna, nosaukums, f"{dala:.0%}", paskaidrojums, dala)


def zimet_grafiku(audekls, rindas):
    """Uzzīmē aizņemtās RAM grafiku uz tk.Canvas ("audekla")."""
    # Notīrām iepriekšējo zīmējumu (funkciju izsauc atkārtoti, mainot loga izmēru)
    audekls.delete("all")
    platums = audekls.winfo_width()
    augstums = audekls.winfo_height()

    vertibas = [skaitlis(rinda[RAM_AIZNEMTS]) for rinda in rindas]
    zinamas = [v for v in vertibas if v is not None]
    if not zinamas:
        audekls.create_text(
            platums / 2, augstums / 2, text="Nav RAM datu", font=FONTS, fill=PELEKS
        )
        return

    videja = sum(zinamas) / len(zinamas)
    virsraksts = (
        f"Aizņemtā RAM (GiB):  min {min(zinamas):.1f}  ·  "
        f"vid. {videja:.1f}  ·  max {max(zinamas):.1f}"
    )
    # Canvas koordinātas: (0, 0) ir augšējais kreisais stūris, y aug uz leju
    audekls.create_text(
        14, 16, text=virsraksts, anchor="w", font=FONTS_TREKNS, fill=TEKSTS
    )

    # Zīmēšanas laukuma malas (atstājam vietu uzrakstiem)
    kreisa, laba = 60, platums - 40
    augsa, apaksa = 42, augstums - 30
    y_min, y_max = ass_robezas(zinamas)

    # Horizontālās palīglīnijas ar vērtībām
    for i in range(5):
        y = apaksa - (apaksa - augsa) * i / 4
        audekls.create_line(kreisa, y, laba, y, fill=LINIJA)
        vertiba = y_min + (y_max - y_min) * i / 4
        audekls.create_text(
            kreisa - 8, y, text=f"{vertiba:.1f}", anchor="e", font=FONTS_MAZS
        )

    # Katram mērījumam aprēķinām vietu uz X ass
    skaits = len(rindas)
    if skaits == 1:
        x_vietas = [(kreisa + laba) / 2]
    else:
        x_vietas = [kreisa + (laba - kreisa) * i / (skaits - 1) for i in range(skaits)]

    # Punktu koordinātas; zip() iet cauri diviem sarakstiem vienlaikus
    punkti = []
    for x, vertiba in zip(x_vietas, vertibas):
        if vertiba is not None:
            y = apaksa - (apaksa - augsa) * (vertiba - y_min) / (y_max - y_min)
            punkti.append((x, y))

    # Līnijai vajag vismaz divus punktus
    if len(punkti) > 1:
        audekls.create_line(punkti, fill=ZILS, width=2)
    # Ja punktu ir ļoti daudz, apļus nezīmējam, citādi tie saplūst
    if len(punkti) <= 100:
        for x, y in punkti:
            audekls.create_oval(x - 4, y - 4, x + 4, y + 4, fill=ZILS, outline=KARTITE)

    # Laiki zem X ass: ne vairāk, kā ietilpst, lai uzraksti nepārklātos.
    # Teksts "2026-12-22 19:16:31": [11:] ir laiks, [5:16] - datums un laiks
    viena_diena = rindas[0][LAIKS][:10] == rindas[-1][LAIKS][:10]
    dala = slice(11, None) if viena_diena else slice(5, 16)
    maksimums = max(2, int((laba - kreisa) // 90))
    # -(-a // b) ir dalīšana ar noapaļošanu uz augšu
    solis = max(1, -(-(skaits - 1) // (maksimums - 1)))
    for i in range(0, skaits, solis):
        audekls.create_text(
            x_vietas[i], apaksa + 14, text=rindas[i][LAIKS][dala], font=FONTS_MAZS
        )


def izveidot_tabulu(vecaks, rinda):
    """Parāda nemainīgo informāciju no pēdējā mērījuma divās kolonnās."""
    tabula = tk.Frame(vecaks, bg=KARTITE, padx=14, pady=10)
    # 1. un 3. kolonnā ir vērtības - tām atdodam brīvo platumu
    tabula.columnconfigure(1, weight=1)
    tabula.columnconfigure(3, weight=1)

    def suna(teksts, rindas_nr, kolonna, krasa, platums=1):
        """Ieliek tekstu vienā tabulas šūnā."""
        tk.Label(
            tabula, text=teksts, font=FONTS, bg=KARTITE, fg=krasa, anchor="w"
        ).grid(
            row=rindas_nr, column=kolonna, columnspan=platums, sticky="w", padx=(0, 16)
        )

    # enumerate() dod gan kārtas numuru, gan pašu elementu
    for pirma_kolonna, saraksts in ((0, TABULA_KREISA), (2, TABULA_LABA)):
        for numurs, (nosaukums, kolonna) in enumerate(saraksts):
            suna(nosaukums, numurs, pirma_kolonna, PELEKS)
            # "or" aizstāj tukšu vērtību ar domuzīmi
            suna(rinda[kolonna] or "—", numurs, pirma_kolonna + 1, TEKSTS)

    sakums = max(len(TABULA_KREISA), len(TABULA_LABA))
    for numurs, (nosaukums, kolonna) in enumerate(TABULA_PLATA, start=sakums):
        suna(nosaukums, numurs, 0, PELEKS)
        suna(rinda[kolonna] or "—", numurs, 1, TEKSTS, platums=3)

    return tabula


def saglabat_attelu(logs, paplasinajums):
    """Saglabā loga attēlu darba mapē; paplasinajums ir "png" vai "pdf"."""
    # Importējam šeit, lai bez Pillow pārējais logs joprojām darbotos
    try:
        from PIL import ImageGrab
    except ImportError:
        messagebox.showerror(
            "Trūkst Pillow",
            "Saglabāšanai jāinstalē Pillow:\n\npython -m pip install pillow\n\n"
            f"Izmantotais Python: {sys.executable}",
            parent=logs,
        )
        return

    # Laika zīmogs nosaukumā, lai iepriekšējie faili netiktu pārrakstīti
    zimogs = datetime.now().strftime("%Y%m%d_%H%M%S")
    cels = Path.cwd() / f"dashboard_{zimogs}.{paplasinajums}"
    # update() liek tkinter pabeigt zīmēšanu pirms attēla uzņemšanas
    logs.update()
    try:
        if sys.platform == "win32":
            # logs.frame() atgriež loga identifikatoru kā 16. sistēmas tekstu.
            # Tiek uzņemts tikai šis logs, pat ja to daļēji aizsedz cits.
            attels = ImageGrab.grab(window=int(logs.frame(), 16))
        else:
            # Citās sistēmās uzņemam ekrāna taisnstūri, kurā atrodas logs
            x, y = logs.winfo_rootx(), logs.winfo_rooty()
            robezas = (x, y, x + logs.winfo_width(), y + logs.winfo_height())
            attels = ImageGrab.grab(bbox=robezas)
        # Pillow formātu (PNG vai PDF) nosaka pēc faila paplašinājuma.
        # PDF neatbalsta caurspīdīgumu, tāpēc pārvēršam uz RGB.
        # resolution (punkti collā) nosaka PDF lapas izmēru.
        attels.convert("RGB").save(cels, resolution=96)
    except (OSError, TypeError) as kluda:
        # OSError - neizdevās uzņemt vai ierakstīt;
        # TypeError - pārāk veca Pillow versija, kas nepazīst "window"
        messagebox.showerror("Neizdevās saglabāt", str(kluda), parent=logs)
        return
    messagebox.showinfo("Saglabāts", f"Fails saglabāts:\n{cels}", parent=logs)


def noapalota_poga(vecaks, teksts, komanda):
    """Izveido pogu ar noapaļotiem stūriem un atgriež to.

    tk.Button stūrus noapaļot nevar, tāpēc pogu uzzīmējam uz tk.Canvas.
    komanda - funkcija, ko izsauc, nospiežot pogu.
    """
    platums, augstums, radiuss = 130, 34, 12
    # takefocus=1 - pogu var izvēlēties arī ar Tab taustiņu
    poga = tk.Canvas(
        vecaks,
        width=platums,
        height=augstums,
        bg=FONS,
        highlightthickness=0,
        cursor="hand2",
        takefocus=1,
    )

    # Noapaļotu taisnstūri saliekam no vienas krāsas figūrām: četriem apļiem
    # stūros un diviem taisnstūriem, kas aizpilda vidu. Visām figūrām dodam
    # kopīgu birku (tag) "fons", lai to krāsu varētu mainīt uzreiz
    d = 2 * radiuss  # stūra apļa diametrs
    izskats = {"fill": ZILS, "outline": "", "tags": "fons"}
    for x in (0, platums - d):
        for y in (0, augstums - d):
            # **izskats nodod vārdnīcas saturu kā nosauktus parametrus
            poga.create_oval(x, y, x + d, y + d, **izskats)
    poga.create_rectangle(radiuss, 0, platums - radiuss, augstums, **izskats)
    poga.create_rectangle(0, radiuss, platums, augstums - radiuss, **izskats)
    poga.create_text(
        platums / 2, augstums / 2, text=teksts, font=FONTS, fill=KARTITE
    )

    def krasot(krasa):
        poga.itemconfigure("fons", fill=krasa)

    def nospiest(notikums):
        # Atjaunojam parasto krāsu, lai saglabātajā attēlā poga nebūtu tumša
        krasot(ZILS)
        komanda()

    def atlaist_peli(notikums):
        # Kā īstai pogai: ja peli atlaiž ārpus pogas, nekas nenotiek
        if 0 <= notikums.x < platums and 0 <= notikums.y < augstums:
            nospiest(notikums)

    poga.bind("<ButtonRelease-1>", atlaist_peli)
    # Tastatūra: Enter vai atstarpes taustiņš, kad poga ir izvēlēta
    poga.bind("<Return>", nospiest)
    poga.bind("<space>", nospiest)
    # Tumšāka krāsa, kad virs pogas ir pele vai tā izvēlēta ar Tab
    for notikums_sakas, notikums_beidzas in (
        ("<Enter>", "<Leave>"),
        ("<FocusIn>", "<FocusOut>"),
    ):
        poga.bind(notikums_sakas, lambda notikums: krasot(ZILS_TUMSS))
        poga.bind(notikums_beidzas, lambda notikums: krasot(ZILS))
    return poga


def izveidot_logu(rindas, faila_nosaukums):
    """Izveido galveno logu ar visiem datiem un atgriež to."""
    pedeja = rindas[-1]  # indekss -1 ir saraksta pēdējais elements

    logs = tk.Tk()
    logs.title(f"Sistēmas informācija - {faila_nosaukums}")
    logs.geometry("1000x700")
    logs.minsize(850, 620)
    logs.configure(bg=FONS, padx=10, pady=10)

    # ----- Galvene -----
    galvene = tk.Frame(logs, bg=FONS)
    galvene.pack(fill="x", padx=5, pady=(0, 8))
    tk.Label(
        galvene, text=pedeja[DATORS], font=FONTS_LIELS, bg=FONS, fg=TEKSTS
    ).pack(side="left")
    # lambda vajadzīga, lai saglabat_attelu neizpildītos uzreiz, bet tikai pēc
    # klikšķa. side="right" liek elementus no labās puses, tāpēc PDF pogu
    # pievienojam pirmo - tā atradīsies vistālāk pa labi
    noapalota_poga(
        galvene, "Saglabāt PDF", lambda: saglabat_attelu(logs, "pdf")
    ).pack(side="right", padx=(8, 0))
    noapalota_poga(
        galvene, "Saglabāt PNG", lambda: saglabat_attelu(logs, "png")
    ).pack(side="right", padx=(12, 0))
    apraksts = (
        f"Pēdējais mērījums: {pedeja[LAIKS]}\n"
        f"Mērījumi: {len(rindas)}, sākot no {rindas[0][LAIKS]}"
    )
    tk.Label(
        galvene, text=apraksts, font=FONTS, bg=FONS, fg=PELEKS, justify="right"
    ).pack(side="right")

    # ----- Kartītes -----
    kartites = tk.Frame(logs, bg=FONS)
    kartites.pack(fill="x")
    # Trīs vienāda platuma kolonnas
    for kolonna in range(3):
        kartites.columnconfigure(kolonna, weight=1, uniform="kartites")
    resursa_kartite(kartites, 0, "RAM", pedeja[RAM_AIZNEMTS], pedeja[RAM_KOPA])
    resursa_kartite(
        kartites,
        1,
        f"Disks {pedeja[DISKS_SAKNE]}",
        pedeja[DISKS_AIZNEMTS],
        pedeja[DISKS_KOPA],
    )
    izveidot_kartiti(
        kartites, 2, "Dators darbojas", pedeja[DARBOJAS], "kopš ieslēgšanas"
    )

    # ----- Tabula -----
    # Tabulu pievienojam pirms grafika ar side="bottom", lai, samazinot logu,
    # saruktu grafiks, nevis pazustu tabula
    izveidot_tabulu(logs, pedeja).pack(side="bottom", fill="x", padx=5)

    # ----- Grafiks -----
    audekls = tk.Canvas(logs, bg=KARTITE, height=200, highlightthickness=0)
    # expand=True - grafiks aizņem visu atlikušo vietu
    audekls.pack(fill="both", expand=True, padx=5, pady=10)
    # bind() piesaista funkciju notikumam: <Configure> notiek, kad audekls
    # parādās vai maina izmēru. lambda ir īsa funkcija bez nosaukuma
    audekls.bind("<Configure>", lambda notikums: zimet_grafiku(audekls, rindas))

    return logs


def main():
    """Nolasa parametrus un failu, tad parāda logu."""
    parseris = argparse.ArgumentParser(
        description="Parāda system_info.py CSV datus vienā logā."
    )
    # nargs="?" - parametru drīkst nenorādīt; tad izmanto default vērtību
    parseris.add_argument(
        "fails",
        nargs="?",
        default=CSV_FAILS,
        type=Path,
        help=f"CSV fails (noklusējums: {CSV_FAILS})",
    )
    argumenti = parseris.parse_args()

    try:
        rindas = nolasit_datus(argumenti.fails)
    except (OSError, ValueError, csv.Error) as kluda:
        # OSError - faila nav vai to nevar atvērt;
        # ValueError - nav datu, trūkst kolonnu vai cits faila kodējums
        sys.exit(
            f"Neizdevās nolasīt {argumenti.fails}: {kluda}\n"
            "Datus var izveidot ar: python system_info.py --csv"
        )

    logs = izveidot_logu(rindas, argumenti.fails.name)
    # mainloop() rāda logu un gaida lietotāja darbības, līdz logu aizver
    logs.mainloop()


if __name__ == "__main__":
    main()
