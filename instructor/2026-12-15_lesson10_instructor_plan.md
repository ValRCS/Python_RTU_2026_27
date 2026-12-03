# 10. nodarbība — Datu bāzes un SQL

2026-12-15, 17:45–21:40. [Studentu lapa](https://valrcs.github.io/Python_RTU_2026_27/lessons/10-sqlite/) · [Skripti](../lessons/10_sqlite/README.md) · [Dzīvā programmēšana](../lessons/10_sqlite/live_coding/README.md).
Pirms nodarbības: pārbaudi python -c "import sqlite3; print(sqlite3.sqlite_version)", izpildi unittest un abus notebook. Nav ārēju pakotņu. Izmanto fiktīvus datus.

| Laiks | Darbs |
|---|---|
| 17:45–18:00 | CSV/JSON/API atkārtojums, datu noturība |
| 18:00–18:25 | Tabula, ieraksts, shēma, atslēga, 01–02 |
| 18:25–18:50 | 03–04 INSERT/SELECT, cursor, tuple |
| 18:50–19:00 | Pārtraukums |
| 19:00–19:25 | 05–06 filtrēšana, kārtošana, COUNT, GROUP BY |
| 19:25–19:40 | 07–08 UPDATE/DELETE, WHERE un parametri |
| 19:40–19:50 | Pārtraukums |
| 19:50–20:05 | 09 transakcijas un kļūdu laboratorija |
| 20:05–20:20 | 10 JSON → SQL, dublikāti |
| 20:20–21:05 | A1–A4; B/C ātrākajiem |
| 21:05–21:20 | Risinājumi, testi, jautājumi |
| 21:20–21:40 | 11 JOIN un 12 indeksi; CLI/Flask saikne |

Kontrolpunkti: 5 uzdevumi; nepabeigtie ID 1,4; grupas (0,2),(1,3); lietotājs 1 — 3 uzdevumi, 2 pabeigti; atkārtots imports 5; pēc id 4 pabeigšanas 4 pabeigti.
Kļūdas: OperationalError → SQL sintakse/tabulas nosaukums; ProgrammingError → parametru skaits; IntegrityError → constraints; aizmirsts commit → atver vēlreiz; nepareizs faila ceļš → Path.resolve. UPDATE bez WHERE skar visas rindas — demonstrē tikai atmiņā un rollback. with db pārvalda transakciju, neaizver savienojumu. Primārās atslēgas nav saraksta indeksi.
Ja grupa atpaliek, JOIN un indeksus demonstrē īsi, nepārvēršot tos par obligāto patstāvīgo uzdevumu. Nākamreiz Flask var izmantot database_tools funkcijas, bet tīmekļa serveri nelieto šajā nodarbībā. No 2024/25 sql_lite.ipynb saglabāta savienojumu un kortežu ideja; uzlabota atkārtojamība un drošība.
