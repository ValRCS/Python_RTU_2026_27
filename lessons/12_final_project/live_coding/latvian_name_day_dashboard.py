"""Latvijas vārda dienu kalendārs (Windows un macOS).

Palaišana:  python latvian_name_day_dashboard.py
Vajadzīgs:  python -m pip install lv-namedays

Logā redzams:
    1. mēneša kalendārs ar tradicionālā saraksta vārdiem (šodiena izcelta);
    2. izvēlētās dienas vārdi - tradicionālais un paplašinātais saraksts;
    3. vārda meklēšana (var rakstīt bez garumzīmēm: "karlis" atrod "Kārlis");
    4. nākamo 7 dienu vārda dienas.

Taustiņi: bultiņas - cita diena, PageUp/PageDown - cits mēnesis,
Ctrl+T (macOS: Cmd+T) - šodien, Ctrl+F (Cmd+F) - meklēt.
"""

import sys
import tkinter as tk
import unicodedata
from calendar import monthrange
from datetime import date, timedelta
from tkinter import font as tkfont
from tkinter import ttk

from lv_namedays import NameDayDB

MENESI = (
    "janvāris", "februāris", "marts", "aprīlis", "maijs", "jūnijs",
    "jūlijs", "augusts", "septembris", "oktobris", "novembris", "decembris",
)
NEDELAS_DIENAS = (
    "Pirmdiena", "Otrdiena", "Trešdiena", "Ceturtdiena",
    "Piektdiena", "Sestdiena", "Svētdiena",
)
ISIE_NOSAUKUMI = ("P", "O", "T", "C", "Pk", "S", "Sv")

MAC = sys.platform == "darwin"

FONS = "#f2f4f7"
KARTITE = "#ffffff"
TEKSTS = "#1f2937"
PELEKS = "#6b7280"
ZILS = "#2563eb"
GAISI_ZILS = "#dbeafe"
SARKANS = "#dc2626"

db = NameDayDB()


def vardi(diena, saraksts):
    """Vārdi datumam. 29. februārim datos ir "-" vai tukšs saraksts."""
    return [v for v in saraksts.get(f"{diena:%m-%d}", []) if v != "-"]


def vienkarsot(teksts):
    """ "Kārlis" -> "karlis", lai var meklēt bez garumzīmēm un mīkstinājumiem."""
    # NFKD sadala "ā" burtā "a" un atsevišķā garumzīmē, ko pēc tam atmetam
    dalas = unicodedata.normalize("NFKD", teksts.casefold())
    return "".join(z for z in dalas if not unicodedata.combining(z))


def datuma_teksts(diena):
    return f"{diena.day}. {MENESI[diena.month - 1]}"


def attalums(diena, sodien):
    """Cik tālu datums ir no šodienas: "Rīt", "Pēc 5 dienām" utt."""
    starpiba = (diena - sodien).days
    if starpiba in (-1, 0, 1):
        return {-1: "Vakar", 0: "Šodien", 1: "Rīt"}[starpiba]
    n = abs(starpiba)
    # Latviski: "pēc 21 dienas", bet "pēc 11 dienām"
    dienas = "dienas" if n % 10 == 1 and n % 100 != 11 else "dienām"
    return f"{'Pēc' if starpiba > 0 else 'Pirms'} {n} {dienas}"


# Meklēšanas indekss: (vienkāršots vārds, vārds, "MM-DD")
INDEKSS = [
    (vienkarsot(vards), vards, kods)
    for kods in db.namedays_ext
    for vards in dict.fromkeys(db.namedays.get(kods, []) + db.namedays_ext[kods])
    if vards != "-"
]


class Kalendars(tk.Tk):
    """Galvenais logs."""

    def __init__(self):
        super().__init__()
        self.title("Latvijas vārda dienas")
        self.geometry("1100x720")
        self.minsize(950, 640)
        self.configure(bg=FONS)

        self.sodien = date.today()
        self.izveleta = self.sodien
        self.pirma = self.sodien  # kalendāra pirmās šūnas datums
        self.saraksta_datumi = []

        self.f_mazs = self.fonts(9)
        self.f_parasts = self.fonts(10)
        self.f_trekns = self.fonts(11, "bold")
        self.f_liels = self.fonts(16, "bold")

        self.izveidot_izvelni()
        self.izveidot_galveni()
        # Paneli pievieno pirms kalendāra, lai, sašaurinot logu, tas nepazustu
        self.izveidot_paneli()
        self.izveidot_kalendaru()
        self.piesaistit_taustinus()

        self.atjaunot()
        self.atjaunot_sarakstu()
        self.after(60_000, self.parbaudit_datumu)

    def fonts(self, izmers, svars="normal"):
        """Operētājsistēmas noklusētais fonts vajadzīgajā izmērā."""
        fonts = tkfont.nametofont("TkDefaultFont").copy()
        # macOS tāda paša izmēra burti izskatās mazāki nekā Windows
        fonts.configure(size=izmers + (3 if MAC else 0), weight=svars)
        return fonts

    def teksts(self, vecaks, fonts=None, krasa=TEKSTS, **opcijas):
        """Label ar tādu pašu fonu kā vecāka elementam."""
        return tk.Label(
            vecaks, font=fonts or self.f_parasts, fg=krasa, bg=vecaks["bg"], **opcijas
        )

    def izveidot_izvelni(self):
        josla = tk.Menu(self)
        izvelne = tk.Menu(josla, tearoff=False)
        josla.add_cascade(label="Kalendārs", menu=izvelne)
        self.configure(menu=josla)

        modifikators = "Command" if MAC else "Control"
        saisne = "Command" if MAC else "Ctrl"
        for nosaukums, taustins, komanda in (
            ("Šodien", "t", self.uz_sodienu),
            ("Meklēt vārdu", "f", self.fokuset_meklesanu),
        ):
            izvelne.add_command(
                label=nosaukums,
                command=komanda,
                accelerator=f"{saisne}+{taustins.upper()}",
            )
            # accelerator tikai parāda tekstu; taustiņu piesaista bind_all()
            self.bind_all(f"<{modifikators}-{taustins}>", lambda e, k=komanda: k())
        izvelne.add_separator()
        izvelne.add_command(label="Iziet", command=self.destroy)
        if MAC:
            # Cmd+Q un lietotnes izvēlnes "Quit"
            self.createcommand("tk::mac::Quit", self.destroy)
        else:
            self.bind_all("<Control-q>", lambda e: self.destroy())

    def izveidot_galveni(self):
        galvene = tk.Frame(self, bg=FONS)
        galvene.pack(fill="x", padx=12, pady=10)
        for uzraksts, solis in (("◀", -1), ("▶", 1)):
            ttk.Button(
                galvene,
                text=uzraksts,
                width=3,
                command=lambda s=solis: self.mainit_menesi(s),
            ).pack(side="left", padx=(0, 4))
        ttk.Button(galvene, text="Šodien", command=self.uz_sodienu).pack(side="left")
        self.menesa_teksts = self.teksts(galvene, self.f_liels)
        self.menesa_teksts.pack(side="left", padx=16)

    def izveidot_paneli(self):
        """Labās puses panelis: izvēlētā diena, meklēšana un saraksts."""
        panelis = tk.Frame(self, bg=KARTITE, width=320, padx=14, pady=12)
        panelis.pack(side="right", fill="y", padx=(0, 12), pady=(0, 12))
        # Paneļa platums nemainās atkarībā no teksta garuma
        panelis.pack_propagate(False)

        self.datuma_virsraksts = self.teksts(panelis, self.f_trekns, anchor="w")
        self.datuma_virsraksts.pack(fill="x")
        self.attaluma_teksts = self.teksts(panelis, krasa=PELEKS, anchor="w")
        self.attaluma_teksts.pack(fill="x")
        self.vardu_teksts = self.teksts(
            panelis, self.f_liels, ZILS, anchor="w", justify="left", wraplength=290
        )
        self.vardu_teksts.pack(fill="x", pady=8)

        self.teksts(
            panelis, krasa=PELEKS, text="Paplašinātais saraksts", anchor="w"
        ).pack(fill="x")
        ramis = tk.Frame(panelis, bg=KARTITE)
        ramis.pack(fill="x")
        ritjosla = ttk.Scrollbar(ramis)
        ritjosla.pack(side="right", fill="y")
        self.paplasinatais = tk.Text(
            ramis,
            height=7,
            width=1,
            wrap="word",
            font=self.f_parasts,
            bg=FONS,
            fg=TEKSTS,
            relief="flat",
            padx=6,
            pady=4,
            yscrollcommand=ritjosla.set,
        )
        self.paplasinatais.pack(side="left", fill="x", expand=True)
        ritjosla.configure(command=self.paplasinatais.yview)

        self.teksts(panelis, krasa=PELEKS, text="Meklēt vārdu", anchor="w").pack(
            fill="x", pady=(12, 2)
        )
        self.vaicajums = tk.StringVar(self)
        self.meklesana = tk.Entry(
            panelis,
            textvariable=self.vaicajums,
            font=self.f_parasts,
            bg=FONS,
            fg=TEKSTS,
            insertbackground=TEKSTS,
        )
        self.meklesana.pack(fill="x", ipady=3)
        self.meklesana.bind("<Return>", lambda e: self.izveleties_no_saraksta(0))
        self.meklesana.bind("<Escape>", lambda e: self.vaicajums.set(""))

        self.saraksta_virsraksts = self.teksts(panelis, self.f_trekns, anchor="w")
        self.saraksta_virsraksts.pack(fill="x", pady=(10, 2))
        self.saraksts = tk.Listbox(
            panelis,
            font=self.f_parasts,
            bg=KARTITE,
            fg=TEKSTS,
            relief="flat",
            highlightthickness=0,
            exportselection=False,
        )
        self.saraksts.pack(fill="both", expand=True)
        self.saraksts.bind("<<ListboxSelect>>", self.saraksta_klikskis)
        # trace_add izsauc funkciju katru reizi, kad meklēšanas teksts mainās
        self.vaicajums.trace_add("write", self.atjaunot_sarakstu)

    def izveidot_kalendaru(self):
        rezgis = tk.Frame(self, bg=FONS)
        rezgis.pack(side="left", fill="both", expand=True, padx=12, pady=(0, 12))
        for k, nosaukums in enumerate(ISIE_NOSAUKUMI):
            rezgis.columnconfigure(k, weight=1, uniform="diena")
            krasa = SARKANS if k >= 5 else PELEKS
            self.teksts(rezgis, self.f_trekns, krasa, text=nosaukums).grid(
                row=0, column=k
            )
        for r in range(1, 7):
            rezgis.rowconfigure(r, weight=1, uniform="nedela")

        # 6 nedēļas x 7 dienas. Šūnas veido no Label, jo macOS neļauj mainīt
        # tk.Button fona krāsu. Rāmis ap šūnu ir izvēlētās dienas apmale
        self.sunas = []
        for i in range(42):
            ramis = tk.Frame(rezgis, padx=2, pady=2)
            ramis.grid(row=i // 7 + 1, column=i % 7, sticky="nsew", padx=1, pady=1)
            suna = tk.Label(
                ramis,
                width=1,
                height=1,
                anchor="nw",
                justify="left",
                font=self.f_mazs,
                padx=4,
                pady=2,
                cursor="hand2",
            )
            suna.pack(fill="both", expand=True)
            suna.bind("<Button-1>", lambda e, nr=i: self.klikskis_suna(nr))
            self.sunas.append((ramis, suna))

    def klikskis_suna(self, numurs):
        # Fokusu atdodam logam, lai pēc meklēšanas atkal darbojas bultiņas
        self.focus_set()
        self.izveleties(self.pirma + timedelta(days=numurs))

    def piesaistit_taustinus(self):
        for taustins, dienas in (
            ("<Left>", -1), ("<Right>", 1), ("<Up>", -7), ("<Down>", 7)
        ):
            self.piesaistit(taustins, lambda n=dienas: self.parvietoties(n))
        self.piesaistit("<Prior>", lambda: self.mainit_menesi(-1))  # Page Up
        self.piesaistit("<Next>", lambda: self.mainit_menesi(1))  # Page Down

    def piesaistit(self, taustins, komanda):
        def apstradat(notikums):
            # Teksta laukos un sarakstā šie taustiņi darbojas kā parasti
            if not isinstance(notikums.widget, (tk.Entry, tk.Listbox, tk.Text)):
                komanda()

        self.bind(taustins, apstradat)

    def parvietoties(self, dienas):
        self.izveleties(self.izveleta + timedelta(days=dienas))

    def izveleties(self, diena):
        self.izveleta = diena
        self.atjaunot()

    def uz_sodienu(self):
        self.izveleties(self.sodien)

    def fokuset_meklesanu(self):
        self.meklesana.focus_set()
        self.meklesana.select_range(0, "end")

    def mainit_menesi(self, solis):
        # Mēnešus skaitām no 0, lai pāreja pāri gadam notiktu pati
        gads, menesis = divmod(
            self.izveleta.year * 12 + self.izveleta.month - 1 + solis, 12
        )
        # 31. janvāris + mēnesis = februāra pēdējā diena
        diena = min(self.izveleta.day, monthrange(gads, menesis + 1)[1])
        self.izveleties(date(gads, menesis + 1, diena))

    def atjaunot(self):
        """Pārzīmē kalendāru un izvēlētās dienas informāciju."""
        izveleta = self.izveleta
        menesa_sakums = izveleta.replace(day=1)
        # Kalendārs sākas ar pirmdienu nedēļā, kurā ir mēneša 1. datums
        self.pirma = menesa_sakums - timedelta(days=menesa_sakums.weekday())
        self.menesa_teksts.configure(
            text=f"{MENESI[izveleta.month - 1].capitalize()} {izveleta.year}"
        )

        for i, (ramis, suna) in enumerate(self.sunas):
            diena = self.pirma + timedelta(days=i)
            rindas = [str(diena.day)] + [
                v if len(v) <= 14 else v[:13] + "…"
                for v in vardi(diena, db.namedays)[:4]
            ]
            savs = diena.month == izveleta.month
            fons = KARTITE if savs else FONS
            if diena == self.sodien:
                fons = GAISI_ZILS
            ramis.configure(bg=ZILS if diena == izveleta else fons)
            suna.configure(
                text="\n".join(rindas), bg=fons, fg=TEKSTS if savs else PELEKS
            )

        pamata = vardi(izveleta, db.namedays)
        papildu = [v for v in vardi(izveleta, db.namedays_ext) if v not in pamata]
        self.datuma_virsraksts.configure(
            text=f"{NEDELAS_DIENAS[izveleta.weekday()]}, {datuma_teksts(izveleta)}"
        )
        self.attaluma_teksts.configure(text=attalums(izveleta, self.sodien))
        self.vardu_teksts.configure(text=", ".join(pamata) or "Nav vārda dienu")
        # Text lauku var mainīt tikai "normal" stāvoklī
        self.paplasinatais.configure(state="normal")
        self.paplasinatais.delete("1.0", "end")
        self.paplasinatais.insert("1.0", ", ".join(papildu) or "—")
        self.paplasinatais.configure(state="disabled")

    def nakama_reize(self, kods):
        """Tuvākais datums (šodien vai vēlāk) kodam "MM-DD"."""
        menesis, diena = map(int, kods.split("-"))
        datums = date(self.sodien.year, menesis, diena)
        if datums < self.sodien:
            datums = datums.replace(year=datums.year + 1)
        return datums

    def atjaunot_sarakstu(self, *_):
        """Bez meklēšanas rāda tuvākās dienas, citādi - atrastos vārdus."""
        meklejam = vienkarsot(self.vaicajums.get().strip())
        if meklejam:
            # Vispirms vārdi, kas SĀKAS ar meklēto, pēc tam pārējie
            atrasti = sorted(
                (x for x in INDEKSS if meklejam in x[0]),
                key=lambda x: (not x[0].startswith(meklejam), x[0]),
            )
            ieraksti = []
            for _, vards, kods in atrasti:
                datums = self.nakama_reize(kods)
                ieraksti.append((f"{vards} – {datuma_teksts(datums)}", datums))
            virsraksts = f"Atrasti: {len(ieraksti)}" if ieraksti else "Vārds nav atrasts"
        else:
            ieraksti = []
            for n in range(1, 8):
                datums = self.sodien + timedelta(days=n)
                nosaukumi = ", ".join(vardi(datums, db.namedays)) or "—"
                ieraksti.append((f"{datuma_teksts(datums)}: {nosaukumi}", datums))
            virsraksts = "Tuvākās vārda dienas"

        self.saraksta_virsraksts.configure(text=virsraksts)
        self.saraksta_datumi = [datums for _, datums in ieraksti]
        self.saraksts.delete(0, "end")
        for uzraksts, _ in ieraksti:
            self.saraksts.insert("end", uzraksts)

    def izveleties_no_saraksta(self, numurs):
        if numurs < len(self.saraksta_datumi):
            self.izveleties(self.saraksta_datumi[numurs])

    def saraksta_klikskis(self, notikums):
        if izvele := self.saraksts.curselection():
            self.izveleties_no_saraksta(izvele[0])

    def parbaudit_datumu(self):
        """Ja logs ir atvērts pāri pusnaktij, atjauno šodienas datumu."""
        jauna = date.today()
        if jauna != self.sodien:
            if self.izveleta == self.sodien:
                self.izveleta = jauna
            self.sodien = jauna
            self.atjaunot()
            self.atjaunot_sarakstu()
        self.after(60_000, self.parbaudit_datumu)


if __name__ == "__main__":
    Kalendars().mainloop()