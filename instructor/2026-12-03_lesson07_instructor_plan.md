# 7. nodarbība — pasniedzēja plāns (2026-12-03)

Mērķis: pāreja no 6. nodarbības CSV failiem uz JSON, ārējām pakotnēm un notebook. 8. nodarbībā requests un Beautiful Soup, 9. nodarbībā JSON no REST API. Saglabā vienu datu kopu, lai izmaiņas būtu saprotamas.

| Laiks | Saturs | Demonstrācija / pārbaude |
|---|---|---|
| 17:45–18:00 | TXT/CSV, list/dict, funkcijas | expenses.csv un expenses.json; kur rodas float? |
| 18:00–18:40 | JSON | 01–05: type, dumps/loads, ligzdoti dati, load/dump, kļūdas |
| 18:40–18:50 | Pārtraukums | |
| 18:50–19:30 | pip, venv, interpretatora izvēle | terminālis, sys.executable, pip show; VS Code .venv |
| 19:30–19:40 | Pārtraukums | |
| 19:40–20:20 | Notebook, Colab, Matplotlib | 09 notebook, 07–08 grafiki, JSON analīzes notebook |
| 20:20–21:05 | Patstāvīgais darbs | 7.1–7.4, palīdzība instalācijā, papildu 7.5–7.12 |
| 21:05–21:15 | Risinājumu apspriešana | 4 ieraksti >3 EUR, 22.90; kopā 35.00 |
| 21:15–21:40 | Papildu | nested loops, pandas vai atkārtojums atkarībā no grupas |

## Sagatavošana

- Atver repozitorija sakni VS Code; atjaunini kursa failus. Sagatavo .venv un Microsoft Python/Jupyter paplašinājumus. Atver termināli, pārbaudi Python un pip versijas, instalē no requirements.txt.
- Pārbaudi `python -m unittest discover -s lessons/07_notebooks_json -p "test_*.py"`; palaid grafiku un notebook no tīra kodola. Sagatavo Colab rezerves saiti un JSON failu.
- JSON skripti strādā bez ārējām pakotnēm. Ja instalācija aizņem >10 min, pārej uz Colab (ja internets darbojas) vai turpini JSON. Neliec visiem konfigurēt abas vides.

## Dzīvās programmēšanas scenārijs

### JSON (40 min)

1. Parādi vienādus CSV un JSON datus; jautā, kāpēc CSV summa ir str, bet JSON number. Atkārto list/dict no 4. nodarbības.
2. Ar 01–02 parādi type pirms/pēc, True/true, None/null, ensure_ascii un indent. Liec paredzēt json.loads('[1,2]') tipu. Demonstrē TypeError kopai.
3. Atver recipes.json, soli pa solim piekļūsti data["recipes"][0]["ingredients"][1] (burkāns). Liec studentiem atrast otrās receptes minūtes (25).
4. 04 json_workflow.py: lasi, filtrē ar funkciju, izsauc assert, raksti jaunu failu. Pārbaude: 5 food, 13.50 EUR; kopā 35.00 EUR. Atgādini 5. nodarbības testus.
5. 05: lieks komats, vienpēdiņas, trūkstoša atslēga, nepareizs tips, faila ceļš. Nerādi tikai sintakses kļūdas — derīgs JSON var neatbilst prasītajai struktūrai.

### Pakotnes (40 min)

Parādi PyPI → pip → venv → import. Atšķir standarta json no matplotlib; beautifulsoup4/bs4 kā nākamās nodarbības piemērs. Terminālī (ne >>>) izveido .venv, pārbaudi pip versiju, instalē requirements.txt, izvēlies interpretatoru. Parādi sys.executable, matplotlib.__file__. Ja PowerShell bloķē aktivizāciju, lieto tiešo .venv Python; nemaini sistēmas drošības politiku. Demonstrē nepareizas vides izvēli, nevis bojā sistēmas Python.

### Notebook un grafiki (40 min)

Atver 09_first_notebook.ipynb. Palaid otro šūnu pēc restartēšanas pirms pirmās: NameError. Palaid pirmo, maini kodu, bet nepalaid: vecs x. Restart/Run All. Parādi Markdown, Shift+Enter, kernel izvēli, darba mapi, saglabāšanu. Colab atšķir lokālos failus no runtime, parādi augšupielādi/lejupielādi. Ar 07 parādi vienkāršus sarakstu grafikus, tad 08 izdevumu diagrammu, savefig pirms show. Ja laika maz, lieto gatavo JSON notebook un vienu grafiku.

## Patstāvīgais darbs un diferenciācija

7.1 grāmatu JSON; 7.2 izdevumi >3 EUR (4, 22.90); 7.3 notebook (2, 10, 6.0); 7.4 sakārtota horizontāla diagramma (35.00 EUR). Palīdzi ar ceļiem un kodolu. Vājākie var sākt 7.4 ar gatavām summām; ātrākie 7.5–7.12. Pēc 45 min apspried nevis tikai gala kodu, bet arī izvēlēto tipu, filtra nosacījumu un faila atrašanās vietu.

## Resursi

- [Dzīvās programmēšanas secība](../lessons/07_notebooks_json/live_coding/README.md)
- [Studentu piemēri](../lessons/07_notebooks_json/README.md)
- [Uzdevumi](../exercises/07_notebooks_json/README.md) · [Risinājumi](../exercises/07_notebooks_json/solutions.md)
- [Interaktīvā lapa](https://valrcs.github.io/Python_RTU_2026_27/lessons/07-notebooks-json/)
- [JSON analīzes notebook Colab](https://colab.research.google.com/github/ValRCS/Python_RTU_2026_27/blob/main/lessons/07_notebooks_json/09_json_files_and_analysis.ipynb)

## Papildinājums — pārbaudes lapa pirms nodarbības

- [ ] Atjaunini main; expenses.csv un expenses.json satur 10 ierakstus un 35 EUR. Netīrā kopija ir expenses_live_coding.csv.
- [ ] Windows: `py -m venv .venv`, `.\.venv\Scripts\python.exe -m pip install -r lessons/07_notebooks_json/requirements.txt`.
- [ ] macOS/Linux: `python3 -m venv .venv`, `.venv/bin/python -m pip install -r lessons/07_notebooks_json/requirements.txt`.
- [ ] Izvēlies .venv Python interpretatoru un notebook kernel; pārbaudi `sys.executable`.
- [ ] Palaid JSON vienībtestus; pārbaudi 09 notebook no tīra kodola, JSON un PNG failu output mapē.
- [ ] Atver Colab rezerves saiti un pārbaudi, ka nav nepieciešams klonēt repozitoriju.
- [ ] Sagatavo 11 notebook patstāvīgajam darbam; demonstrē TODO pārbaudi, bet nerisini uzdevumus priekšā.

| Nodarbības posms | Papildmateriāls |
|---|---|
| JSON un ligzdotas struktūras | 07_nested_json.ipynb, 01–05 skripti |
| Pakotnes un vide | 06_environment_diagnostics.py, 10_packages_and_environments.ipynb |
| Kernel un šūnu secība | live_coding/09_first_notebook.ipynb |
| Datu analīze un grafiki | 09_json_files_and_analysis.ipynb, pēc vajadzības 06_expense_analysis.ipynb |
| Patstāvīgais darbs | 11_lesson07_independent_practice.ipynb |
| Papildu | 12_pandas_bonus.ipynb |

**Laika prioritāte:** nav jāizpilda visi notebook stundas laikā. 09 ir galvenais, 07 un 10 ir atbalsts, 12 tikai ātrākajiem. Atstāj 45 min patstāvīgajam darbam.

- [10_packages_and_environments.ipynb](../lessons/07_notebooks_json/10_packages_and_environments.ipynb) · [Colab](https://colab.research.google.com/github/ValRCS/Python_RTU_2026_27/blob/main/lessons/07_notebooks_json/10_packages_and_environments.ipynb) — Pakotņu un vides diagnostika.
- [11_lesson07_independent_practice.ipynb](../lessons/07_notebooks_json/11_lesson07_independent_practice.ipynb) · [Colab](https://colab.research.google.com/github/ValRCS/Python_RTU_2026_27/blob/main/lessons/07_notebooks_json/11_lesson07_independent_practice.ipynb) — Patstāvīgais darbs ar TODO un pārbaudēm.
- [12_pandas_bonus.ipynb](../lessons/07_notebooks_json/12_pandas_bonus.ipynb) · [Colab](https://colab.research.google.com/github/ValRCS/Python_RTU_2026_27/blob/main/lessons/07_notebooks_json/12_pandas_bonus.ipynb) — Pandas (papildu).
- [live_coding/09_first_notebook.ipynb](../lessons/07_notebooks_json/live_coding/09_first_notebook.ipynb) · [Colab](https://colab.research.google.com/github/ValRCS/Python_RTU_2026_27/blob/main/lessons/07_notebooks_json/live_coding/09_first_notebook.ipynb) — Pasniedzēja notebook.
