# 9. nodarbība — patstāvīgais darbs (20:20–21:05)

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
