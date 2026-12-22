# Sistēmas panelis

Flask lietotne, kas pārlūkā tiešraidē rāda datora stāvokli: procesoru, atmiņu, diskus, tīklu un aktīvākos procesus. Tā ir [system_info.py](../live_coding/system_info.py) un [system_info_dashboard.py](../live_coding/system_info_dashboard.py) ideju turpinājums, bet darbojas patstāvīgi: mapi var nokopēt un palaist atsevišķi. Pēc instalēšanas internets nav vajadzīgs.

## Palaišana

Windows (PowerShell), no repozitorija saknes:

```powershell
cd lessons/12_final_project/system_dashboard
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python app.py
```

macOS un Linux:

```bash
cd lessons/12_final_project/system_dashboard
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python app.py
```

Atver http://127.0.0.1:5050/. Apturi ar Ctrl+C.

| Opcija | Nozīme |
|---|---|
| `--port 5051` | cits ports, ja 5050 ir aizņemts |
| `--bez-vestures` | neveidot datubāzi; paliek tikai pēdējās 10 minūtes |

Viens mērījums terminālī, bez tīmekļa servera: `python metrics.py`.

## Kā tas uzbūvēts

```
metrics.py ──> sampler.py ──> app.py ──> static/dashboard.js, grafiki.js
 nomēra         atceras        JSON        uzzīmē
                    └──> storage.py (SQLite, viena rinda minūtē)
```

| Posms | Fails | Nodarbība | Kā pārbaudīt |
|---|---|---|---|
| 1. Mērījumi | [metrics.py](metrics.py) | 5. funkcijas | `python metrics.py` |
| 2. Mērītājs un API | [sampler.py](sampler.py), [app.py](app.py) | 11. Flask | http://127.0.0.1:5050/api/live |
| 3. Lapa | [templates/index.html](templates/index.html) | 8. HTML | skaitļi mainās bez pārlādēšanas |
| 4. Grafiki | [static/grafiki.js](static/grafiki.js) | gatavs rīks | pārlūka rīkos (F12) atver Network |
| 5. Vēsture | [storage.py](storage.py) | 10. SQLite | pēc pārstartēšanas 24 h grafiks saglabājas |
| 6. Testi | [test_system_dashboard.py](../test_system_dashboard.py) | 12. testēšana | komanda zemāk |

JavaScript kursā nemācām, tāpēc `static/` faili ir gatavi lietošanai. Python daļu ir vērts izlasīt visu.

Adreses: `/api/info`, `/api/live`, `/api/history?range=10m|24h|7d`, `/export.csv?range=10m|24h|7d`.

## Kļūda, kas neizskatās pēc kļūdas

Vienkāršākais risinājums būtu mērīt tieši maršrutā:

```python
@app.get("/slodze")
def slodze():
    return {"cpu": psutil.cpu_percent()}
```

Kods strādā, bet ik pa laikam atbild `0.0` arī tad, ja procesors ir noslogots. `cpu_percent()` salīdzina ar iepriekšējo izsaukumu tajā pašā pavedienā, bet Flask katram pieprasījumam izmanto jaunu pavedienu. Tāpēc mēra tikai [sampler.py](sampler.py), un maršruts nolasa pēdējo rezultātu. Šādu kļūdu neatrod ar "programma palaidās" — jāsalīdzina rezultāts ar gaidīto.

## Kāpēc skaitļi var atšķirties no Task Manager

- **CPU.** psutil mēra, cik ilgi procesors bijis aizņemts. Task Manager atkarībā no Windows versijas var ņemt vērā arī frekvenci, tāpēc rādīt vairāk.
- **Procesi.** Vienādi nosauktos procesus saskaitām, un 100 % ir viss procesors. RAM skaitlī ir arī procesu kopīgi izmantotā atmiņa, tāpēc grupas summa mēdz būt lielāka nekā Task Manager.
- **Darbības laiks.** Windows ar "ātro startēšanu" (Fast Startup) skaitītāju atiestata tikai pēc Restart.
- **Tīkls.** Loopback un Hyper-V/WSL `vEthernet` saskarnes neskaitām. Aktīvs VPN var tikt saskaitīts divreiz.
- **"nav datu"** nozīmē, ka vērtību neizdevās noteikt. Tā nav nulle.

Temperatūras panelī nav: psutil tās Windows un macOS sistēmās nenolasa.

## Drošība un privātums

- Panelis atbild tikai šim datoram (127.0.0.1), un tajā nav darbību, kas kaut ko maina.
- Procesiem redzams tikai nosaukums, nevis komandrinda, kurā mēdz būt paroles.
- Datora nosaukums un ceļi ir paslēpti, līdz nospied pogu. Pirms ekrāna kopīgošanas pārbaudi arī procesu sarakstu: programmu nosaukumi ir redzami.
- `vesture.db` paliek šajā mapē, un Git to ignorē. Tajā ir tikai skaitļi, nevis procesu nosaukumi. To droši var izdzēst, kad panelis apturēts.

## CSV fails

Atdalītājs ir komats, decimālzīme — punkts, tāpat kā pārējos kursa failos. Ātrumi ir baitos sekundē. 24 stundu un 7 dienu failā ir viena rinda minūtē. Ja Excel visu ieliek vienā kolonnā, izmanto **Dati → No teksta/CSV**.

## Testi

No repozitorija saknes, ar instalētām atkarībām:

```bash
python -m unittest discover -s lessons/12_final_project -p test_system_dashboard.py -v
```

Pēdējais tests palaiž īstu serveri un gaida īstus mērījumus. GitHub Actions to pašu dara Windows, macOS un Linux sistēmās.

## Ko pamēģināt pašam

1. Funkcijā `grupet_procesus` maini `skaits` no 8 uz 5. Vai kāds tests to pamana? Kāpēc?
2. Pievieno `statistika()` mediānu un testu tai.
3. Pievieno maršrutu `/api/diski`, kas atgriež tikai diskus, un testu tam.
4. Palūdz MI aģentam pievienot brīdinājumu, ja diskā paliek mazāk par 10 GiB. Pirms pieņem izmaiņas, izlasi tās un pārbaudi, vai ir tests.
