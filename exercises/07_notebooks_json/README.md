# 7. nodarbības uzdevumi (20:20–21:05)

Izmanto vienu notebook vidi (VS Code vai Colab). 7.1–7.2 neprasa ārējas pakotnes. Skriptus palaid no repozitorija saknes; avota failus nemaini. Ja instalācija neizdodas, 7.4 sāc ar dotajām summām vai lieto Colab.

**Notebook veidne:** [GitHub](../../lessons/07_notebooks_json/11_lesson07_independent_practice.ipynb) · [Colab](https://colab.research.google.com/github/ValRCS/Python_RTU_2026_27/blob/main/lessons/07_notebooks_json/11_lesson07_independent_practice.ipynb). TODO šūnas sākotnēji ir nepabeigtas; aizpildi un palaid pārbaudes.

## 7.1. Personīgā grāmatu kolekcija (10 min)

Izveido trīs grāmatu vārdnīcas (title, author, year, read). Saglabā output/books.json, nolasi, ar assert pārbaudi vienādību.

**Sagaidāmais:** 3 ieraksti; atjaunotais saraksts sakrīt ar sākotnējo.

**Padoms:** json.dump, json.load, encoding='utf-8'; izveido output mapi.

## 7.2. Izdevumi virs 3 EUR (10 min)

Nolasi datasets/expenses.json. Atlasi ierakstus, kuru amount_eur ir stingri lielāks par 3, saglabā output/large_expenses.json, izdrukā skaitu un summu.

**Sagaidāmais:** 4 ieraksti; 22.90 EUR.

**Padoms:** Cikls, if, append; salīdzini skaitļus, nevis virknes.

## 7.3. Mana pirmā analīzes piezīmju grāmata (10 min)

Izveido Markdown virsrakstu, vienā koda šūnā numbers = [2, 4, 6, 8, 10], citās šūnās minimumu, maksimumu un vidējo. Restartē kodolu un Run All; saglabā .ipynb.

**Sagaidāmais:** 2, 10, 6.0.

**Padoms:** min, max, sum, len. Katru komentārā atdalīto daļu ievieto savā šūnā.

## 7.4. Sakārtota izdevumu diagramma (15 min)

Izmanto kategoriju summas no JSON, sakārto kategorijas pēc summas augošā secībā, izveido horizontālu diagrammu, saglabā output/sorted_expenses.png. Pārbaudi kopējo summu.

**Sagaidāmais:** household, transport, food, books; 35.00 EUR; PNG fails.

**Padoms:** Ja laika maz, sāc ar dotajām summām, pēc tam aprēķini no faila. Colab izmanto JSON notebook totals vārdnīcu un lejupielādē PNG.

```python
# Pagaidu dati, kamēr pārbaudi diagrammu:
totals = {"food": 13.50, "transport": 3.00, "books": 15.60, "household": 2.90}
# sorted(totals, key=totals.get) sakārto atslēgas pēc vērtībām.
# Izmanto plt.barh, plt.savefig un plt.show.
```

## Papildu izaicinājumi

- **7.5 CSV → JSON → CSV:** Pārveido visus 10 ierakstus abos virzienos. Saglabā jaunos failus output mapē; CSV lasot pārveido amount_eur par float. Pārbaude: 10 ieraksti, 35.00 EUR.
- **7.6 Ātrās receptes:** No recipes.json atlasi receptes, kuru minutes < 30. Pārbaude: Cepti kartupeļi (25), Burkānu salāti (15).
- **7.7 Sastāvdaļu biežums:** Ar vārdnīcu saskaiti sastāvdaļas visās receptēs. Pārbaude: kartupelis un burkāns: 2; pārējās: 1.
- **7.8 JSON labošana:** Salabo {'city': 'Rīga'}, {"ok": True}, {"x": 1,}. Pārbaudi ar json.loads. Pārbaude: Trīs derīgi JSON teksti; dubultpēdiņas, true, bez lieka komata.
- **7.9 Struktūras validācija:** Pārbaudi, vai ieraksts ir dict, amount_eur ir int vai float, un nav bool. Izmēģini arī trūkstošu atslēgu un virkni. Pārbaude: Atļauj 2.5; noraidi {}, '2.5' un True laukā amount_eur.
- **7.10 Atkārtoti lietojama funkcija:** Izveido filter_expenses(expenses, category); pārbaudi transport un nezināmu kategoriju. Pārbaude: 2 ieraksti, 3.00 EUR; tukšs saraksts.
- **7.11 Pandas grupēšana:** Ar read_csv un groupby aprēķini kategoriju summas. Salīdzini ar parasto ciklu. Pārbaude: 13.50, 3.00, 15.60, 2.90 EUR.
- **7.12 Notebook atskaite:** Izveido notebook ar datu avotu, kopsavilkumu, JSON failu un PNG diagrammu. Restartē un Run All. Pārbaude: 10 ieraksti, 35.00 EUR; divi saglabāti faili.

[Risinājumi un interaktīvā prakse](https://valrcs.github.io/Python_RTU_2026_27/lessons/07-notebooks-json/#prakse) · [Python piemēri](../../lessons/07_notebooks_json/README.md)
