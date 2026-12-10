# Dzīvās programmēšanas secība

## Galvenais notebook ceļš
1. [JSON API un Pandas](../04_json_api_and_pandas.ipynb) · [Colab](https://colab.research.google.com/github/ValRCS/Python_RTU_2026_27/blob/main/lessons/09_rest_apis/04_json_api_and_pandas.ipynb) — no HTTP līdz Excel/CSV, izpilde secīgi.
2. [Latvijas laikapstākļi](../05_real_world_weather_analysis.ipynb) · [Colab](https://colab.research.google.com/github/ValRCS/Python_RTU_2026_27/blob/main/lessons/09_rest_apis/05_real_world_weather_analysis.ipynb) — paralēlie JSON saraksti, laika rindas un pilsētu salīdzināšana.
3. [Patstāvīgais darbs](../06_lesson09_independent_practice.ipynb) · [Colab](https://colab.research.google.com/github/ValRCS/Python_RTU_2026_27/blob/main/lessons/09_rest_apis/06_lesson09_independent_practice.ipynb) — uzdevumi ar pašpārbaudi.

Instalē `python -m pip install -r lessons/09_rest_apis/requirements-analysis.txt`. Vispirms pārbaudi LIVE=False, pēc tam vienu reālu GET; neuzdod visai grupai reizē veikt atkārtotus pieprasījumus. Pārlūkā parādi raw JSON. Mācību dati nav faktiskas API atbildes. 

## Alternatīva: īsie Python skripti
No repozitorija saknes: python -m pip install -r lessons/09_rest_apis/requirements.txt.
Palaid katru skriptu ar python lessons/09_rest_apis/<fails>.py. Pēc noklusējuma bez tīkla.

1. [01](../01_first_request.py): response pret dict; --live tikai pēc savienojuma pārbaudes.
2. [02](../02_query_parameters.py): params un lokāls filtrs; paredzi 2.
3. [03](../03_nested_api_data.py): dict → list → dict → list → str.
4. [04](../04_recipe_filtering.py): cikls, any; 4 ātras, 3 kartupeļu.
5. [05](../05_recipe_statistics.py): Counter; salt 4.
6. [06](../06_error_handling.py): tīkla, HTTP, JSON, struktūras kļūdas; --live izvēles.
7. [07](../07_export_data.py): JSON, CSV, atpakaļlasīšana.
8. [08](../08_post_request.py): simulēts 201; --live mācību serveris, izmaiņas nesaglabā.
9. [09](../09_weather_api.py): fiktīvi dati; --live prognoze; --plot pēc matplotlib uzstādīšanas.
10. [10](../10_authentication_bonus.py): tikai simulācija bez --live. Nekad nerādi atslēgu.

Pirms katra piemēra palūdz paredzēt tipu vai rezultātu; testus izpildi bez tīkla. Ja internets nestrādā, turpini ar lokāliem paraugiem.
