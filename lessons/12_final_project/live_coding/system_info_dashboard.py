"""Parāda system_info.py saglabātos CSV datus vienā logā.

Palaišana:
    python system_info_dashboard.py            nolasa system_info.csv darba mapē
    python system_info_dashboard.py cits.csv   nolasa norādīto failu
Loga apskatei ārējas bibliotēkas nav vajadzīgas. Tikai "Saglabāt PNG" un
"Saglabāt PDF" izmanto bibliotēku Pillow:  python -m pip install pillow

Datus vispirms izveido ar:  python system_info.py --csv
Ja failu nevar nolasīt, logā parādās paskaidrojums, ko darīt.
Failu nolasa, to atverot. Lai redzētu jaunus mērījumus, atver to vēlreiz.

Loga augšā ir izvēlne "Fails": atvērt CSV, saglabāt PNG vai PDF, iziet.

Zem izvēlnes ir monitora josla: poga "Sākt monitoru" mēra datora stāvokli ik
pēc slīdnī izvēlētā sekunžu skaita. Ieķeksējot "Saglabāt CSV failā", mērījumus
ieraksta jaunā failā vai pievieno esošam.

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

# sys - sys.platform operētājsistēmas noteikšanai un sys.executable
import sys

# tkinter - Python standarta bibliotēka logiem un grafikai; saīsinām par tk
import tkinter as tk

# deque - saraksts ar maksimālo garumu: pilnā sarakstā vecākais elements pazūd
from collections import deque

# datetime - pašreizējais laiks mērījumiem un saglabāto failu nosaukumiem
from datetime import datetime

# Path - ērts veids, kā strādāt ar failu ceļiem
from pathlib import Path

# filedialog - faila izvēles logs; messagebox - nelieli uznirstoši ziņojumu logi
from tkinter import filedialog, messagebox

# Faila nosaukumu, mērīšanu un saglabāšanu ņemam no system_info.py, lai tie būtu
# definēti tikai vienā vietā. Abiem skriptiem jāatrodas vienā mapē.
from system_info import CSV_FAILS, saglabat_csv, savakt_datus

# Cik pēdējos monitora mērījumus paturēt atmiņā un rādīt grafikā
MAKS_MERIJUMI = 600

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


def izveidot_kartiti(vecaks, kolonna, ar_joslu=False):
    """Izveido tukšu kartīti un atgriež funkciju, kas tajā ieraksta datus.

    ar_joslu=True pievieno aizpildījuma joslu.
    """
    # Frame ir taisnstūra konteiners, kurā ievieto citus elementus
    kartite = tk.Frame(vecaks, bg=KARTITE, padx=14, pady=10)
    # grid() izvieto elementus tabulā pēc rindas (row) un kolonnas (column);
    # sticky="nsew" izstiepj elementu uz visām pusēm (north, south, east, west)
    kartite.grid(row=0, column=kolonna, sticky="nsew", padx=5)

    # Label ir teksta elements; anchor="w" līdzina pa kreisi.
    # pack() liek elementus citu zem cita; fill="x" izstiepj visā platumā
    virsraksta_teksts = tk.Label(
        kartite, font=FONTS_TREKNS, bg=KARTITE, fg=PELEKS, anchor="w"
    )
    virsraksta_teksts.pack(fill="x")
    vertibas_teksts = tk.Label(
        kartite, font=FONTS_LIELS, bg=KARTITE, fg=TEKSTS, anchor="w"
    )
    vertibas_teksts.pack(fill="x")

    if ar_joslu:
        josla = tk.Canvas(
            kartite, width=100, height=10, bg=LINIJA, highlightthickness=0
        )
        josla.pack(fill="x", pady=4)
        aizpildijums = tk.Frame(josla)

    paskaidrojuma_teksts = tk.Label(
        kartite, font=FONTS, bg=KARTITE, fg=PELEKS, anchor="w"
    )
    paskaidrojuma_teksts.pack(fill="x")

    def atjaunot(virsraksts, vertiba, paskaidrojums, dala=None):
        """Ieraksta kartītē jaunus datus; dala (0..1) ir joslas aizpildījums."""
        virsraksta_teksts.configure(text=virsraksts)
        vertibas_teksts.configure(text=vertiba)
        paskaidrojuma_teksts.configure(text=paskaidrojums)
        if not ar_joslu:
            return
        if dala is None:
            # place_forget() paslēpj elementu
            aizpildijums.place_forget()
            return
        # Krāsa brīdina, ja resurss ir gandrīz pilns
        if dala < 0.7:
            krasa = ZALS
        elif dala < 0.9:
            krasa = ORANZS
        else:
            krasa = SARKANS
        aizpildijums.configure(bg=krasa)
        # place() ar relwidth aizņem norādīto daļu no joslas platuma,
        # arī tad, ja loga izmēru maina
        aizpildijums.place(relwidth=dala, relheight=1)

    return atjaunot


def atjaunot_resursu(atjaunot, nosaukums, aiznemts_teksts, kopa_teksts):
    """Aizpilda kartīti resursam ar aizņemto un kopējo apjomu (RAM, disks)."""
    aiznemts = skaitlis(aiznemts_teksts)
    kopa = skaitlis(kopa_teksts)
    # "not kopa" ir patiess gan None, gan 0 gadījumā (ar 0 dalīt nedrīkst)
    if aiznemts is None or not kopa:
        atjaunot(nosaukums, "—", "neizdevās noteikt")
        return
    dala = aiznemts / kopa
    paskaidrojums = f"aizņemti {aiznemts:.1f} no {kopa:.1f} GiB"
    atjaunot(nosaukums, f"{dala:.0%}", paskaidrojums, dala)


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


def izveidot_tabulu(vecaks):
    """Izveido tabulu divās kolonnās.

    Atgriež pāri: (tabula, funkcija, kas tajā ieraksta viena mērījuma datus).
    """
    tabula = tk.Frame(vecaks, bg=KARTITE, padx=14, pady=10)
    # 1. un 3. kolonnā ir vērtības - tām atdodam brīvo platumu
    tabula.columnconfigure(1, weight=1)
    tabula.columnconfigure(3, weight=1)

    def suna(teksts, rindas_nr, kolonna, krasa, platums=1):
        """Ieliek tekstu vienā tabulas šūnā un atgriež šo Label."""
        elements = tk.Label(
            tabula, text=teksts, font=FONTS, bg=KARTITE, fg=krasa, anchor="w"
        )
        elements.grid(
            row=rindas_nr, column=kolonna, columnspan=platums, sticky="w", padx=(0, 16)
        )
        return elements

    vertibu_sunas = []  # pāri (Label, CSV kolonnas nosaukums)

    # enumerate() dod gan kārtas numuru, gan pašu elementu
    for pirma_kolonna, saraksts in ((0, TABULA_KREISA), (2, TABULA_LABA)):
        for numurs, (nosaukums, kolonna) in enumerate(saraksts):
            suna(nosaukums, numurs, pirma_kolonna, PELEKS)
            elements = suna("", numurs, pirma_kolonna + 1, TEKSTS)
            vertibu_sunas.append((elements, kolonna))

    sakums = max(len(TABULA_KREISA), len(TABULA_LABA))
    for numurs, (nosaukums, kolonna) in enumerate(TABULA_PLATA, start=sakums):
        suna(nosaukums, numurs, 0, PELEKS)
        elements = suna("", numurs, 1, TEKSTS, platums=3)
        vertibu_sunas.append((elements, kolonna))

    def atjaunot(rinda):
        for elements, kolonna in vertibu_sunas:
            # "or" aizstāj tukšu vērtību ar domuzīmi
            elements.configure(text=rinda[kolonna] or "—")

    return tabula, atjaunot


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
    # Birka "teksts" ļauj vēlāk nomainīt pogas uzrakstu
    poga.create_text(
        platums / 2,
        augstums / 2,
        text=teksts,
        font=FONTS,
        fill=KARTITE,
        tags="teksts",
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


def paradit_datus(logs, saturs):
    """Ieliek konteinerā "saturs" galveni, kartītes, grafiku un tabulu.

    Atgriež funkciju, kas tos aizpilda ar mērījumu rindām. To var izsaukt
    atkārtoti: elementus neveido no jauna, tāpēc logs nemirgo.
    """
    rindas = []

    # ----- Galvene -----
    galvene = tk.Frame(saturs, bg=FONS)
    galvene.pack(fill="x", padx=5, pady=(0, 8))
    datora_teksts = tk.Label(galvene, font=FONTS_LIELS, bg=FONS, fg=TEKSTS)
    datora_teksts.pack(side="left")
    # lambda vajadzīga, lai saglabat_attelu neizpildītos uzreiz, bet tikai pēc
    # klikšķa. side="right" liek elementus no labās puses, tāpēc PDF pogu
    # pievienojam pirmo - tā atradīsies vistālāk pa labi
    noapalota_poga(
        galvene, "Saglabāt PDF", lambda: saglabat_attelu(logs, "pdf")
    ).pack(side="right", padx=(8, 0))
    noapalota_poga(
        galvene, "Saglabāt PNG", lambda: saglabat_attelu(logs, "png")
    ).pack(side="right", padx=(12, 0))
    apraksta_teksts = tk.Label(
        galvene, font=FONTS, bg=FONS, fg=PELEKS, justify="right"
    )
    apraksta_teksts.pack(side="right")

    # ----- Kartītes -----
    kartites = tk.Frame(saturs, bg=FONS)
    kartites.pack(fill="x")
    # Trīs vienāda platuma kolonnas
    for kolonna in range(3):
        kartites.columnconfigure(kolonna, weight=1, uniform="kartites")
    ram_kartite = izveidot_kartiti(kartites, 0, ar_joslu=True)
    diska_kartite = izveidot_kartiti(kartites, 1, ar_joslu=True)
    laika_kartite = izveidot_kartiti(kartites, 2)

    # ----- Tabula -----
    # Tabulu pievienojam pirms grafika ar side="bottom", lai, samazinot logu,
    # saruktu grafiks, nevis pazustu tabula
    tabula, atjaunot_tabulu = izveidot_tabulu(saturs)
    tabula.pack(side="bottom", fill="x", padx=5)

    # ----- Grafiks -----
    audekls = tk.Canvas(saturs, bg=KARTITE, height=200, highlightthickness=0)
    # expand=True - grafiks aizņem visu atlikušo vietu
    audekls.pack(fill="both", expand=True, padx=5, pady=10)
    # bind() piesaista funkciju notikumam: <Configure> notiek, kad audekls
    # parādās vai maina izmēru. lambda ir īsa funkcija bez nosaukuma
    audekls.bind("<Configure>", lambda notikums: zimet_grafiku(audekls, rindas))

    def atjaunot(jaunas_rindas):
        # [:] nomaina saraksta saturu, tāpēc <Configure> redz jaunās rindas
        rindas[:] = jaunas_rindas
        pedeja = rindas[-1]  # indekss -1 ir saraksta pēdējais elements

        datora_teksts.configure(text=pedeja[DATORS])
        apraksta_teksts.configure(
            text=f"Pēdējais mērījums: {pedeja[LAIKS]}\n"
            f"Mērījumi: {len(rindas)}, sākot no {rindas[0][LAIKS]}"
        )
        atjaunot_resursu(ram_kartite, "RAM", pedeja[RAM_AIZNEMTS], pedeja[RAM_KOPA])
        atjaunot_resursu(
            diska_kartite,
            f"Disks {pedeja[DISKS_SAKNE]}",
            pedeja[DISKS_AIZNEMTS],
            pedeja[DISKS_KOPA],
        )
        laika_kartite("Dators darbojas", pedeja[DARBOJAS], "kopš ieslēgšanas")
        atjaunot_tabulu(pedeja)
        zimet_grafiku(audekls, rindas)

    return atjaunot


def izveidot_monitoru(logs, paradit_rindas):
    """Izveido monitora joslu: pogu, intervāla slīdni un saglabāšanas izvēli.

    paradit_rindas - funkcija, kas parāda logā mērījumu rindas.
    Atgriež funkciju, kas aptur monitoru un aizmirst tā mērījumus.
    """
    merijumi = deque(maxlen=MAKS_MERIJUMI)  # rindas, ko rāda logā
    nesaglabatie = deque(maxlen=MAKS_MERIJUMI)  # mērījumi, kas vēl nav failā
    nakamais = None  # ieplānotā mērījuma numurs; None - monitors ir apturēts
    merijumu_fails = None  # kur saglabāt; None - nesaglabāt

    # IntVar un BooleanVar - mainīgie, kas sasaistīti ar loga elementiem
    intervals = tk.IntVar(logs, value=5)
    saglabat = tk.BooleanVar(logs, value=False)

    josla = tk.Frame(logs, bg=FONS)
    josla.pack(fill="x", padx=5, pady=(0, 8))

    def atjaunot_statusu():
        dalas = []
        if nakamais is not None:
            dalas.append(f"Monitorē ik {intervals.get()} s")
        elif merijumi:
            dalas.append("Apturēts")
        if merijumu_fails is not None:
            dalas.append(f"saglabā: {merijumu_fails.name}")
        elif nesaglabatie:
            dalas.append(f"nesaglabāti: {len(nesaglabatie)}")
        statuss.configure(text="  ·  ".join(dalas))

    def saglabat_nesaglabatos():
        nonlocal merijumu_fails
        if merijumu_fails is None:
            return
        try:
            while nesaglabatie:
                saglabat_csv(nesaglabatie[0], merijumu_fails)
                # No saraksta izņemam tikai tad, kad ierakstīšana izdevusies
                nesaglabatie.popleft()
        except (OSError, ValueError, csv.Error) as kluda:
            # Piemēram, fails atvērts Excel vai tajā ir citas kolonnas.
            # Monitors turpina darboties, mērījumi paliek nesaglabāto sarakstā
            merijumu_fails = None
            saglabat.set(False)
            atjaunot_statusu()
            messagebox.showerror("Neizdevās saglabāt", str(kluda), parent=logs)

    def merit():
        nonlocal nakamais
        # after() izsauc funkciju pēc norādītā milisekunžu skaita, neapturot
        # logu (time.sleep() logu "iesaldētu")
        nakamais = logs.after(intervals.get() * 1000, merit)
        dati = savakt_datus(datetime.now().astimezone())
        # Tāda pati vārdnīca, kādu iegūtu, nolasot šo mērījumu no CSV faila
        merijumi.append(
            {f"{sadala}: {nosaukums}": str(v) for sadala, nosaukums, v in dati}
        )
        nesaglabatie.append(dati)
        paradit_rindas(list(merijumi), "monitors")
        saglabat_nesaglabatos()
        atjaunot_statusu()

    def apturet():
        nonlocal nakamais
        if nakamais is not None:
            logs.after_cancel(nakamais)
            nakamais = None
        poga.itemconfigure("teksts", text="Sākt monitoru")
        atjaunot_statusu()

    def parslegt_monitoru():
        if nakamais is not None:
            apturet()
            return
        poga.itemconfigure("teksts", text="Apturēt")
        merit()

    def mainit_intervalu(vertiba):
        nonlocal nakamais
        # Jauno intervālu piemērojam uzreiz, nevis pēc nākamā mērījuma
        if nakamais is not None:
            logs.after_cancel(nakamais)
            nakamais = logs.after(intervals.get() * 1000, merit)
            atjaunot_statusu()

    def parslegt_saglabasanu():
        nonlocal merijumu_fails
        merijumu_fails = None
        if saglabat.get():
            # confirmoverwrite=False - nejautā par pārrakstīšanu, jo esošam
            # failam datus pievieno beigās
            izvele = filedialog.asksaveasfilename(
                parent=logs,
                title="Jauns fails vai esošs, kam pievienot mērījumus",
                initialdir=Path.cwd(),
                initialfile=CSV_FAILS,
                defaultextension=".csv",
                filetypes=(("CSV faili", "*.csv"), ("Visi faili", "*.*")),
                confirmoverwrite=False,
            )
            if izvele:
                merijumu_fails = Path(izvele)
                # Saglabājam arī to, kas izmērīts pirms faila izvēles
                saglabat_nesaglabatos()
            else:
                saglabat.set(False)
        atjaunot_statusu()

    poga = noapalota_poga(josla, "Sākt monitoru", parslegt_monitoru)
    poga.pack(side="left")
    tk.Label(josla, text="Intervāls (s):", font=FONTS, bg=FONS, fg=TEKSTS).pack(
        side="left", padx=(16, 6)
    )
    # Scale ir slīdnis; command izsauc, kad vērtība mainās
    tk.Scale(
        josla,
        from_=1,
        to=60,
        orient="horizontal",
        length=200,
        variable=intervals,
        command=mainit_intervalu,
        font=FONTS_MAZS,
        bg=FONS,
        fg=TEKSTS,
        highlightthickness=0,
    ).pack(side="left")
    tk.Checkbutton(
        josla,
        text="Saglabāt CSV failā",
        variable=saglabat,
        command=parslegt_saglabasanu,
        font=FONTS,
        bg=FONS,
        fg=TEKSTS,
        activebackground=FONS,
    ).pack(side="left", padx=(16, 0))
    statuss = tk.Label(josla, font=FONTS, bg=FONS, fg=PELEKS)
    statuss.pack(side="right")

    def atiestatit():
        nonlocal merijumu_fails
        merijumi.clear()
        nesaglabatie.clear()
        merijumu_fails = None
        saglabat.set(False)
        apturet()

    return atiestatit


def paradit_zinojumu(saturs, virsraksts, teksts):
    """Datu vietā parāda paskaidrojumu loga vidū."""
    zinojums = tk.Frame(saturs, bg=KARTITE, padx=30, pady=24)
    # expand=True bez fill novieto elementu brīvās vietas vidū
    zinojums.pack(expand=True)
    # wraplength - platums pikseļos, pēc kura tekstu pārnes jaunā rindā
    tk.Label(
        zinojums,
        text=virsraksts,
        font=FONTS_TREKNS,
        bg=KARTITE,
        fg=TEKSTS,
        wraplength=700,
    ).pack(pady=(0, 12))
    tk.Label(
        zinojums,
        text=teksts,
        font=FONTS,
        bg=KARTITE,
        fg=PELEKS,
        justify="left",
        wraplength=700,
    ).pack()


def kludas_teksts(cels, kluda):
    """Atgriež saprotamu paskaidrojumu, kāpēc failu neizdevās nolasīt."""
    if isinstance(kluda, FileNotFoundError):
        # resolve() atgriež pilno ceļu, lai būtu redzams, kurā mapē meklēts
        return f"Fails nav atrasts:\n{cels.resolve()}"
    return f"Neizdevās nolasīt failu:\n{cels.resolve()}\n\n{kluda}"


def izveidot_logu(cels):
    """Izveido galveno logu ar izvēlni, parāda faila datus un atgriež logu."""
    logs = tk.Tk()
    logs.title("Sistēmas informācija")
    logs.geometry("1000x700")
    logs.minsize(850, 620)
    logs.configure(bg=FONS, padx=10, pady=10)

    # ----- Izvēlne -----
    # Menu, ko piesaista logam ar menu=..., ir operētājsistēmas izvēlņu josla
    # zem loga virsraksta. tearoff=False - izvēlni nevar "atraut" no joslas
    josla = tk.Menu(logs)
    izvelne = tk.Menu(josla, tearoff=False)
    josla.add_cascade(label="Fails", menu=izvelne)
    logs.configure(menu=josla)

    # Funkcija datu atjaunošanai; None, kamēr datu elementi nav izveidoti
    atjaunot_skatu = None

    def paradit_rindas(rindas, avots):
        """Parāda mērījumu rindas; avots - ko rakstīt loga virsrakstā."""
        nonlocal atjaunot_skatu
        if atjaunot_skatu is None:
            # Pirmajā reizē noņemam paskaidrojumu, ja tāds ir parādīts
            for elements in saturs.winfo_children():
                elements.destroy()
            atjaunot_skatu = paradit_datus(logs, saturs)
            izvelne.entryconfigure("Saglabāt PNG", state="normal")
            izvelne.entryconfigure("Saglabāt PDF", state="normal")
        atjaunot_skatu(rindas)
        logs.title(f"Sistēmas informācija - {avots}")

    atiestatit_monitoru = izveidot_monitoru(logs, paradit_rindas)

    # Datu konteineru pievienojam pēc monitora joslas, lai tas būtu zem tās
    saturs = tk.Frame(logs, bg=FONS)
    saturs.pack(fill="both", expand=True)

    def ieladet(jauns_cels):
        """Nolasa failu un parāda tā datus. Kļūdas gadījumā logu nemaina."""
        rindas = nolasit_datus(jauns_cels)
        atiestatit_monitoru()
        paradit_rindas(rindas, jauns_cels.name)

    def atvert_csv():
        izvele = filedialog.askopenfilename(
            parent=logs,
            title="Atvērt CSV failu",
            initialdir=Path.cwd(),
            filetypes=(("CSV faili", "*.csv"), ("Visi faili", "*.*")),
        )
        # Ja lietotājs nospiež "Atcelt", faila ceļš ir tukšs
        if not izvele:
            return
        jauns_cels = Path(izvele)
        try:
            ieladet(jauns_cels)
        except (OSError, ValueError, csv.Error) as kluda:
            messagebox.showerror(
                "Neizdevās atvērt", kludas_teksts(jauns_cels, kluda), parent=logs
            )

    izvelne.add_command(label="Atvērt CSV…", command=atvert_csv)
    izvelne.add_separator()
    # Kamēr datu nav, saglabāšana ir izslēgta (state="disabled")
    izvelne.add_command(
        label="Saglabāt PNG",
        command=lambda: saglabat_attelu(logs, "png"),
        state="disabled",
    )
    izvelne.add_command(
        label="Saglabāt PDF",
        command=lambda: saglabat_attelu(logs, "pdf"),
        state="disabled",
    )
    izvelne.add_separator()
    # destroy() aizver logu, un mainloop() beidzas
    izvelne.add_command(label="Iziet", command=logs.destroy)

    try:
        ieladet(cels)
    except (OSError, ValueError, csv.Error) as kluda:
        # OSError - faila nav vai to nevar atvērt;
        # ValueError - nav datu, trūkst kolonnu vai cits faila kodējums
        paradit_zinojumu(
            saturs,
            "Nav datu, ko parādīt",
            f"{kludas_teksts(cels, kluda)}\n\n"
            "Ko darīt:\n"
            "• Ja CSV fails jau ir, izvēlnē Fails → Atvērt CSV… norādi to.\n"
            "• Ja faila vēl nav, nospied “Sākt monitoru” un ieķeksē\n"
            "   “Saglabāt CSV failā”, lai mērījumus saglabātu.",
        )

    return logs


def main():
    """Nolasa parametrus, tad parāda logu."""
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

    logs = izveidot_logu(argumenti.fails)
    # mainloop() rāda logu un gaida lietotāja darbības, līdz logu aizver
    logs.mainloop()


if __name__ == "__main__":
    main()
