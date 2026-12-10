# 9. nodarbība — REST API un datu apstrāde (paplašināts plāns)

2026-12-10, 17:45–21:40. [Studentu lapa](https://valrcs.github.io/Python_RTU_2026_27/lessons/09-rest-apis/) · [Materiāli](../lessons/09_rest_apis/README.md) · [Galvenais notebook](https://colab.research.google.com/github/ValRCS/Python_RTU_2026_27/blob/main/lessons/09_rest_apis/04_json_api_and_pandas.ipynb) · [Laikapstākļi](https://colab.research.google.com/github/ValRCS/Python_RTU_2026_27/blob/main/lessons/09_rest_apis/05_real_world_weather_analysis.ipynb) · [Patstāvīgais darbs](https://colab.research.google.com/github/ValRCS/Python_RTU_2026_27/blob/main/lessons/09_rest_apis/06_lesson09_independent_practice.ipynb).

Pirms nodarbības: aktivizē .venv, instalē requirements-analysis.txt, izvēlies kodolu, pārbaudi Run All ar LIVE=False, tad vienu GET. Ja tīkla kļūda, turpini ar skaidri marķētiem sintētiskiem datiem. Pārbaudi API noteikumus, nekad neprojicē atslēgu. Pamatā 7. nodarbības JSON un 8. nodarbības faktiskā HTML rasmošana (grāmatas un SS.COM). Tagad nav vajadzīgs BeautifulSoup.

| Laiks | Darbs |
|---|---|
| 17:45–18:00 | JSON, HTTP, HTML pret API; iepriekšējās nodarbības piemēri |
| 18:00–18:25 | REST, GET, params, statusi, timeout, kļūdas |
| 18:25–18:40 | Galvenais notebook: īsts GET, response.json(), struktūra, lapošana |
| 18:40–18:50 | Pārtraukums |
| 18:50–19:20 | Python transformācija, DataFrame, Excel analoģija, datu kvalitāte |
| 19:20–19:50 | Filtri, kārtošana, groupby, diagrammas, explode pēc tempa |
| 19:50–20:00 | Pārtraukums |
| 20:00–20:30 | Open-Meteo piemērs (vai turpini receptes, ja grupa lēnāka) |
| 20:30–21:15 | Patstāvīgais darbs A1–A4; Pandas alternatīva, B/C ātrākajiem |
| 21:15–21:30 | POST, autentifikācija, galvenes, vides mainīgie, AI API tikai izvēles |
| 21:30–21:40 | Eksports, atpakaļlasīšana, jautājumi, saikne ar SQL |

**Minimums:** GET un statusa pārbaude, JSON struktūras izpēte, viena tabula, filtrs, grupēšana vai apkopošana, CSV. **Papildu:** explode, pivot, slīdošais vidējais, Excel, json_normalize, vairāku lapu ieguve. Nevajag prasīt studentiem API kontu. Saglabā esošos Python skriptus un A līmeņa uzdevumus kā atbalsta ceļu.

Kontrolpunkti galvenajam sintētiskajam paraugam: 18 receptes, 6 virtuves, 3 kartupeļu receptes, 54 sastāvdaļu rindas, 3 receptes ar kopējo laiku ≤30 min un rating ≥4.5. Laikapstākļi: 3 pilsētas × 30 dienas = 90 rindas, mācību dati, ne novērojumi. Tiešsaistes rezultātus nepārbaudi ar fiksētiem skaitļiem. Esošajiem īsajiem piemēriem: 6 receptes, 3 ar potato, salt 4; vidējais 125/6 min.

Kļūdas: ModuleNotFoundError → kodols/pip; Timeout → lokāls paraugs; HTTPError → statuss; JSONDecodeError → Content-Type; KeyError → keys/get; NaN nav nulle. 200 nav shēmas garantija. Atšķir autentifikāciju no autorizācijas. POST uz JSONPlaceholder ir imitācija, nevis pastāvīga rakstīšana.

Nākamreiz SQLite: WHERE, ORDER BY, GROUP BY, COUNT/AVG; viena recepte un vairākas sastāvdaļas sagatavo relāciju izpratni.
