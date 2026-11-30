# 7. nodarbība — Pakotnes, Jupyter/Colab un JSON

[Interaktīvā nodarbība](https://valrcs.github.io/Python_RTU_2026_27/lessons/07-notebooks-json/) · [Uzdevumi](../../exercises/07_notebooks_json/README.md) · [Dati](../../datasets/README.md)

## Sasniedzamie rezultāti
- Atšķirt Python objektu un JSON tekstu; izmantot load/loads/dump/dumps, piekļūt ligzdotām struktūrām un atšķirt sintaksi no datu validācijas.
- Izveidot venv, instalēt ārēju pakotni ar pip, izvēlēties pareizo interpretatoru.
- Izpildīt notebook šūnas secīgi, restartēt kodolu, strādāt lokāli vai Colab.
- Attēlot iepriekšējās nodarbības kategoriju summas ar matplotlib.

## Palaide
Skriptiem atver repozitorija saknes mapi, piemēram, `python lessons/07_notebooks_json/02_json_files.py`. JSON skriptiem vajadzīga tikai standarta bibliotēka. Grafikam un lokālam notebook aktivizētā virtuālajā vidē: `python -m pip install -r lessons/07_notebooks_json/requirements.txt`. VS Code izvēlies .venv interpretatoru/kodolu. Colab lietotāji var atvērt notebook tieši; piemēru dati iekļauti šūnās. Lokāla grafika piemērs izmanto matplotlib, pandas ir tikai papildu tēma.

- [01_json_basics.py](01_json_basics.py)
- [02_json_files.py](02_json_files.py)
- [03_csv_to_json.py](03_csv_to_json.py)
- [04_matplotlib_example.py](04_matplotlib_example.py)
- [08_nested_json.py](08_nested_json.py)
- [05_first_notebook.ipynb](05_first_notebook.ipynb) · [Colab](https://colab.research.google.com/github/ValRCS/Python_RTU_2026_27/blob/main/lessons/07_notebooks_json/05_first_notebook.ipynb)
- [06_expense_analysis.ipynb](06_expense_analysis.ipynb) · [Colab](https://colab.research.google.com/github/ValRCS/Python_RTU_2026_27/blob/main/lessons/07_notebooks_json/06_expense_analysis.ipynb)
- [07_nested_json.ipynb](07_nested_json.ipynb) · [Colab](https://colab.research.google.com/github/ValRCS/Python_RTU_2026_27/blob/main/lessons/07_notebooks_json/07_nested_json.ipynb)

- [09_json_files_and_analysis.ipynb](09_json_files_and_analysis.ipynb) · [Colab](https://colab.research.google.com/github/ValRCS/Python_RTU_2026_27/blob/main/lessons/07_notebooks_json/09_json_files_and_analysis.ipynb) — pilns JSON → filtrs → diagramma → JSON/PNG process.

[Dzīvās programmēšanas piemēri](live_coding/README.md) · [Uzdevumi](../../exercises/07_notebooks_json/README.md) · [Risinājumi](../../exercises/07_notebooks_json/solutions.md)

Testi: `python -m unittest discover -s lessons/07_notebooks_json -p "test_*.py"`. Papildu pandas pakotnes: `python -m pip install -r lessons/07_notebooks_json/requirements-bonus.txt`.

[2024/25 notebook piemēri](https://github.com/ValRCS/Python_RTU_2024_25/tree/main/topic_13_pip_pypi_visualizations) · [JSON piemēri](https://github.com/ValRCS/Python_RTU_2024_25/tree/main/topic_14_json_apis)

[Atpakaļ](../../README.md)
