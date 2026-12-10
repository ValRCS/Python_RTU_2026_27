# 9. nodarbība — patstāvīgais darbs (20:30–21:15)

[Sākuma kods](starter.py) · [Risinājumi](solutions.py) · [Papildu uzdevumi](bonus.md).

Dati (fiktīvi, UTF-8): [uzdevumi](../../datasets/api_todos_sample.json), [receptes](../../datasets/api_recipes_sample.json), [laikapstākļi](../../datasets/api_weather_sample.json).
Bez klonēšanas: lejupielādē no [studentu lapas](https://valrcs.github.io/Python_RTU_2026_27/lessons/09-rest-apis/), ievieto failus savā mapē un nomaini DATA uz Path(".").

## A — minimums

| Nr. | Uzdevums | Laiks | Pārbaude lokālajos datos |
|---|---|---|---|
| 1 | Pirmā uzdevuma id, title, completed; pēc izvēles GET /todos/1 | 7 min | 1, Read API docs, False |
| 2 | 1. lietotāja pabeigtie uzdevumi | 10 min | 2 |
| 3 | Atrodi receptes ar potato (neatkarīgi no reģistra) | 13 min | 3 receptes |
| 4 | Saglabā atlasītos ierakstus JSON vai CSV; nolasi atpakaļ | 15 min | 3 ieraksti |

Mājieni: piekļuve ar [0], vārdnīcas atslēga, for + if, any, json.dump. Tīklā atbildes var atšķirties; neizmanto reālu datu skaitu kā fiksētu testu.

## B un C

[Paplašinājumi](bonus.md). Lēnākajiem: 1–2 un viens eksports ar palīdzību. Ātrākajiem: validācija un funkciju testi.

## Pandas alternatīva
[Patstāvīgais notebook](https://github.com/ValRCS/Python_RTU_2026_27/blob/main/lessons/09_rest_apis/06_lesson09_independent_practice.ipynb) · [Colab](https://colab.research.google.com/github/ValRCS/Python_RTU_2026_27/blob/main/lessons/09_rest_apis/06_lesson09_independent_practice.ipynb). A1–A4 analogi: struktūra → tabula → filtrs → CSV, 7+10+13+15 min. Iekļauti 18 sintētiski ieraksti; pēc savas atbildes pārbaudi atsevišķās šūnas. B: grupēšana un grafiks; C: explode; D: cita API un json_normalize. [Papildu risinājums](pandas_solution.py) darbojas ar esošo sešu recepšu failu un salīdzina ar Python rezultātiem; tas nav 18 ierakstu notebook risinājums.
