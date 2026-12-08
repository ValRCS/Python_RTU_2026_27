# Dzīvā programmēšana — 8. nodarbība

No repozitorija saknes: `python -m pip install -r lessons/08_html_scraping/requirements.txt`.

1. Atver kataloga HTML pārlūkā un ar Inspect atrodi h2 un .price.
2. Atver `01_guided_scraper.py`, atkomentē/izveido katru soli secīgi. Sākumā tikai pirmais virsraksts, tad visi, tad ieraksti.
3. Palaid `02_debugging.py`; pirms katra labojuma lūdz auditoriju paredzēt kļūdu.
4. Pārej uz `../catalog_scraper.py` un `../08_export_csv_json.py`; testi atdala tīklu no parsēšanas.

Palaide: `python lessons/08_html_scraping/live_coding/01_guided_scraper.py` un analoģiski otrajam failam.

## V2 — pakāpeniskās demonstrācijas

Sākotnējie 01/02 paliek pieejami; zemāk īsi, secīgi, izpildāmi soļi. Izvēlies piemērus atbilstoši laikam, nav jāpalaiž visi.

| Fails | Uzsvars |
|---|---|
| [03_html_as_text.py](03_html_as_text.py) | HTML kā str |
| [04_http_requests_live.py](04_http_requests_live.py) | GET / fallback |
| [05_beautiful_soup_live.py](05_beautiful_soup_live.py) | Tag, None, kolekcijas |
| [06_css_selectors_live.py](06_css_selectors_live.py) | Selektoru skaits |
| [07_links_and_urls_live.py](07_links_and_urls_live.py) | href / urljoin |
| [08_catalog_records_live.py](08_catalog_records_live.py) | Tag → str → float |
| [09_tables_live.py](09_tables_live.py) | Rindas, šūnas, EUR/m² |
| [10_data_cleaning_live.py](10_data_cleaning_live.py) | Bojāti dati / 2 derīgi |
| [11_export_live.py](11_export_live.py) | JSON / CSV atpakaļlasīšana |
| [12_functions_and_tests_live.py](12_functions_and_tests_live.py) | Funkcijas un assert |
| [13_pandas_bonus.py](13_pandas_bonus.py) | Pandas pēc izvēles |

Palaide no saknes: `python lessons/08_html_scraping/live_coding/03_html_as_text.py`. Tīkla piemērs 04 lieto vienu pieprasījumu; 13 vajag bonus pakotnes. Pārējie darbojas bez tīkla pēc instalēšanas.

## V3 — notebook

[14_web_scraping_live.ipynb](https://github.com/ValRCS/Python_RTU_2026_27/blob/main/lessons/08_html_scraping/live_coding/14_web_scraping_live.ipynb) · [Colab](https://colab.research.google.com/github/ValRCS/Python_RTU_2026_27/blob/main/lessons/08_html_scraping/live_coding/14_web_scraping_live.ipynb). Izvēlies kodolu, palaid secīgi; maini `use_network` tikai HTTP demonstrācijām. Iekļautie dati, netīrais katalogs, eksports un ārējā kataloga fiktīvais rezerves variants strādā bez tīkla pēc pakotņu instalēšanas. Ārējais piemērs: [10_books_to_scrape.py](../10_books_to_scrape.py).
