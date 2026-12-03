# 7. nodarbība — dzīvās programmēšanas piemēri

Palaid no repozitorija saknes, piemēram, `python lessons/07_notebooks_json/live_coding/01_python_objects_and_json.py`. JSON piemēriem nav pakotņu; grafikam vajag matplotlib. Izvēlies vienu notebook vidi. Failus raksta output mapē.

| Secība | Fails | Ko demonstrēt / pārbaudīt |
|---|---|---|
| 1 | [01_python_objects_and_json.py](01_python_objects_and_json.py) | dict → str → dict; true/True, null/None; assert |
| 2 | [02_json_serialization.py](02_json_serialization.py) | Unicode, indent; TypeError kopai |
| 3 | [03_nested_json_navigation.py](03_nested_json_navigation.py) | recipes → 0 → ingredients → 1; burkāns; divas ātrās receptes |
| 4 | [json_workflow.py](json_workflow.py) | load/dump, funkcijas un testi; 5 food, 13.50 EUR, kopā 35 EUR |
| 5 | [05_json_errors.py](05_json_errors.py) | JSONDecodeError pret struktūras kļūdu; FileNotFoundError |
| 6 | [06_environment_diagnostics.py](06_environment_diagnostics.py) | sys.executable, Path.cwd, pakotnes versija |
| 7 | [07_matplotlib_basics.py](07_matplotlib_basics.py) | Vispirms divi saraksti, tad plot/bar |
| 8 | [08_expense_analysis.py](08_expense_analysis.py) | Funkcijas atkārtota lietošana, PNG; 35.00 EUR |
| 9 | [09_first_notebook.ipynb](09_first_notebook.ipynb) | Nepareiza šūnu secība, vecs x, Restart/Run All · [Colab](https://colab.research.google.com/github/ValRCS/Python_RTU_2026_27/blob/main/lessons/07_notebooks_json/live_coding/09_first_notebook.ipynb) |
| 10 | [10_pandas_bonus.py](10_pandas_bonus.py) | read_csv/groupby, tikai papildu laiks |

Pirms grafikiem terminālī: `python -m pip install -r lessons/07_notebooks_json/requirements.txt`. Pandas papildus: `python -m pip install -r lessons/07_notebooks_json/requirements-bonus.txt`.

Testi: `python -m unittest discover -s lessons/07_notebooks_json -p "test_*.py"`. Pārbauda arī CSV/JSON datu vienādību. Skatīt arī [pasniedzēja plānu](../../../instructor/2026-12-03_lesson07_instructor_plan.md) un [studentu uzdevumus](../../../exercises/07_notebooks_json/README.md).
