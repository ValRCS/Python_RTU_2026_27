# 9. nodarbība — REST API un datu apstrāde

[Interaktīvā lapa](https://valrcs.github.io/Python_RTU_2026_27/lessons/09-rest-apis/) · [Uzdevumi](../../exercises/09_rest_apis/README.md) · [Dzīvā programmēšana](live_coding/README.md).

## Sasniedzamie rezultāti
- Izskaidrot REST resursus, HTTP metodes, URL parametrus un statusus.
- Veikt GET ar requests, timeout, raise_for_status un response.json().
- Izpētīt ligzdotus datus, pārveidot par DataFrame, filtrēt, grupēt, vizualizēt un saglabāt JSON/CSV.
- Atšķirt tīkla, HTTP, JSON un struktūras kļūdas; skaidrot API autentifikāciju un atslēgu drošību.

## Palaide
No repozitorija saknes aktivizētā .venv: `python -m pip install -r lessons/09_rest_apis/requirements.txt`.
Piemērs: `python lessons/09_rest_apis/01_first_request.py`. Visi skripti pēc noklusējuma strādā ar kursa fiktīvajiem datiem vai simulāciju; norādītajos skriptos --live veic tīkla pieprasījumu. --plot prasa requirements-bonus.txt.
Testi: `python -m unittest discover -s lessons/09_rest_apis -p "test_*.py" -v`.

## Skripti
- [01_first_request.py](01_first_request.py)
- [02_query_parameters.py](02_query_parameters.py)
- [03_nested_api_data.py](03_nested_api_data.py)
- [04_recipe_filtering.py](04_recipe_filtering.py)
- [05_recipe_statistics.py](05_recipe_statistics.py)
- [06_error_handling.py](06_error_handling.py)
- [07_export_data.py](07_export_data.py)
- [08_post_request.py](08_post_request.py)
- [09_weather_api.py](09_weather_api.py)
- [10_authentication_bonus.py](10_authentication_bonus.py)
- [api_tools.py](api_tools.py) — kopīgās funkcijas.
- [test_api_processing.py](test_api_processing.py) — testi bez tīkla.

## Galvenais mācību ceļš — API un Pandas
No saknes: `python -m pip install -r lessons/09_rest_apis/requirements-analysis.txt`. Lokālam Jupyter kodolam instalē ipykernel. Colab parasti pakotnes ir pieejamas; ja ne, atkomentē %pip šūnu. Excel eksportam papildus openpyxl.
- [Galvenais notebook — JSON API un Pandas](04_json_api_and_pandas.ipynb) · [Colab](https://colab.research.google.com/github/ValRCS/Python_RTU_2026_27/blob/main/lessons/09_rest_apis/04_json_api_and_pandas.ipynb)
- [Latvijas pilsētu laikapstākļi](05_real_world_weather_analysis.ipynb) · [Colab](https://colab.research.google.com/github/ValRCS/Python_RTU_2026_27/blob/main/lessons/09_rest_apis/05_real_world_weather_analysis.ipynb)
- [Patstāvīgais darbs](06_lesson09_independent_practice.ipynb) · [Colab](https://colab.research.google.com/github/ValRCS/Python_RTU_2026_27/blob/main/lessons/09_rest_apis/06_lesson09_independent_practice.ipynb)

Izpildi Run All ar LIVE=False (sintētiski dati); LIVE=True tikai apzinātai demonstrācijai. Datu avots un izguves laiks tiek saglabāti. Galvenais notebook: 18 mācību receptes; laikapstākļi: 90 mācību rindas. Izvēles Excel eksports un json_normalize piemērs.

Pārbaude: `python -m pip install -r lessons/09_rest_apis/requirements-verification.txt` un `python lessons/09_rest_apis/verify_notebooks.py`.

## Īsie atsauces notebook
- [01_api_basics.ipynb](01_api_basics.ipynb) · [Colab](https://colab.research.google.com/github/ValRCS/Python_RTU_2026_27/blob/main/lessons/09_rest_apis/01_api_basics.ipynb)
- [02_recipe_analysis.ipynb](02_recipe_analysis.ipynb) · [Colab](https://colab.research.google.com/github/ValRCS/Python_RTU_2026_27/blob/main/lessons/09_rest_apis/02_recipe_analysis.ipynb)
- [03_weather_analysis.ipynb](03_weather_analysis.ipynb) · [Colab](https://colab.research.google.com/github/ValRCS/Python_RTU_2026_27/blob/main/lessons/09_rest_apis/03_weather_analysis.ipynb)
Run All izmanto iekļautus fiktīvus datus. Tīkla un diagrammu šūnas ir izvēles.

## Avoti
[JSONPlaceholder](https://jsonplaceholder.typicode.com/guide/) · [DummyJSON](https://dummyjson.com/docs/recipes) · [Open-Meteo](https://open-meteo.com/en/docs) · [Requests](https://requests.readthedocs.io/) · [OpenRouter](https://openrouter.ai/docs) · [2024/25 arhīvs](https://github.com/ValRCS/Python_RTU_2024_25/tree/main/topic_14_json_apis).
Neprasi studentiem kontu vai API atslēgu. AI piemērs ir bonuss ar apzinātu --live, maināmu modeli un iespējamu maksu. Dati lokāli ir mākslīgi, nevis ārējā servisa momentuzņēmums.
