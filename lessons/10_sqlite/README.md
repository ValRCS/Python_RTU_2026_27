# 10. nodarbība — Datu bāzes un SQL

[Interaktīvā lapa](https://valrcs.github.io/Python_RTU_2026_27/lessons/10-sqlite/) · [Uzdevumi](../../exercises/10_sqlite/README.md) · [Dzīvā programmēšana](live_coding/README.md)

## Sasniedzamie rezultāti
- Izskaidrot tabulu, rindu, kolonnu, shēmu, primāro atslēgu un SQLite failu.
- Lietot CREATE TABLE, SELECT, WHERE, ORDER BY, LIMIT, COUNT, GROUP BY un CRUD.
- Savienot Python ar SQLite, lietot parametrus un apstiprināt vai atcelt darījumu.
- Importēt pazīstamus JSON datus; iepazīt relācijas, JOIN un indeksus.

## Palaide
Nav jāinstalē pip pakotnes. No repozitorija saknes: `python lessons/10_sqlite/01_first_database.py`. Piemēri 1–12 lieto atmiņu vai pagaidu failus; 13. piemērs veido pastāvīgu tasks.db darba mapē (vai norādi --db).
Testi: `python -m unittest discover -s lessons/10_sqlite -p "test_*.py" -v`.
Dati: [api_todos_sample.json](../../datasets/api_todos_sample.json), [expenses.csv](../../datasets/expenses.csv) (satur kļūdainu vērtību).

## Skripti
- [01_first_database.py](01_first_database.py)
- [02_create_tables.py](02_create_tables.py)
- [03_insert_records.py](03_insert_records.py)
- [04_select_queries.py](04_select_queries.py)
- [05_filter_sort.py](05_filter_sort.py)
- [06_aggregation.py](06_aggregation.py)
- [07_update_delete.py](07_update_delete.py)
- [08_parameterized_queries.py](08_parameterized_queries.py)
- [09_transactions.py](09_transactions.py)
- [10_import_json.py](10_import_json.py)
- [11_relations_joins.py](11_relations_joins.py)
- [12_indexes_bonus.py](12_indexes_bonus.py)
- [13_task_manager.py](13_task_manager.py)
- [database_tools.py](database_tools.py) — kopīgās funkcijas; transakciju pārvalda izsaucējs.
- [test_database_tools.py](test_database_tools.py) — deterministiski testi.

## Notebook
- [01_sqlite_basics.ipynb](01_sqlite_basics.ipynb) · [Colab](https://colab.research.google.com/github/ValRCS/Python_RTU_2026_27/blob/main/lessons/10_sqlite/01_sqlite_basics.ipynb)
- [02_sqlite_data_analysis.ipynb](02_sqlite_data_analysis.ipynb) · [Colab](https://colab.research.google.com/github/ValRCS/Python_RTU_2026_27/blob/main/lessons/10_sqlite/02_sqlite_data_analysis.ipynb)
Run All izmanto iegultus datus un standarta bibliotēku. Colab darba vide ir īslaicīga; saglabā savu datubāzi ārpus tās.

## Atsauces
[Python sqlite3](https://docs.python.org/3/library/sqlite3.html) · [SQLite SQL](https://sqlite.org/lang.html) · [2024/25 notebook](https://github.com/ValRCS/Python_RTU_2024_25/blob/main/topic_16_road_ahead/sql_lite.ipynb).
