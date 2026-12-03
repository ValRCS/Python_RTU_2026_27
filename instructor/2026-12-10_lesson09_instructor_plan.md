# 9. nodarbība — REST API un datu apstrāde

2026-12-10, 17:45–21:40. [Studentu lapa](https://valrcs.github.io/Python_RTU_2026_27/lessons/09-rest-apis/) · [Skripti](../lessons/09_rest_apis/README.md) · [Dzīvā programmēšana](../lessons/09_rest_apis/live_coding/README.md).

Pirms nodarbības: aktivizē .venv, instalē requests, izpildi unittest. Pārbaudi ārējos API ar vienu GET; ja nav pieejami, demonstrē lokālos datus. Colab Run All neprasa tīklu. Pārbaudi API noteikumus un limitus, nekad neprojicē atslēgu.

| Laiks | Darbs |
|---|---|
| 17:45–18:00 | Atkārto JSON, list/dict, HTTP, HTML pret API |
| 18:00–18:25 | Klients/serveris, REST, GET/POST/PUT/PATCH/DELETE |
| 18:25–18:40 | 01–02: status, json(), params, URL laboratorija |
| 18:40–18:50 | Pārtraukums |
| 18:50–19:15 | 03: ligzdotā JSON izpēte, atslēgas un tipi |
| 19:15–19:30 | 06: timeout, 401/403/429, nederīgs JSON, struktūra |
| 19:30–19:40 | Pārtraukums |
| 19:40–20:00 | 04–05: receptes, any, Counter, vidējais |
| 20:00–20:20 | 07–08: eksports, POST, atslēgas un galvenes |
| 20:20–21:05 | A uzdevumi 7+10+13+15 min; B/C ātrākajiem |
| 21:05–21:15 | Risinājumi, testi, jautājumi |
| 21:15–21:40 | 09 laikapstākļi, lapošana, 10 AI API tikai pēc izvēles |

Kontrolpunkti lokālajiem datiem: 5 uzdevumi, 2 pabeigti lietotājam 1; 6 receptes, 3 ar potato, 4 līdz 20 min, salt 4; vidējais 125/6 min. Laikapstākļi -2, 4, vidēji 1 °C — fiktīvi.

Kļūdu diagnostika: ModuleNotFoundError → interpretators/pip; Timeout → lokāls paraugs; HTTPError → statuss un noteikumi; JSONDecodeError → Content-Type un saturs; KeyError → keys/get; tukši dati → nepārbaudītu dalīšanu nepieļauj. 200 nav shēmas garantija. Atšķir autentifikāciju no autorizācijas, nepublicē noslēpumus. POST uz JSONPlaceholder ir imitācija, nevis pastāvīga rakstīšana.

No 2024/25 pārņemts recepšu un JSONPlaceholder mācību motīvs; novecojušie Heroku URL un pickle nav pamatmateriālā. Nākamreiz strukturētos ierakstus glabāsim SQLite.
