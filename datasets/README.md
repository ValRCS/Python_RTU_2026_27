# Dati praktiskajiem uzdevumiem

Šeit glabājam mazus piemēru datu failus, kurus iespējams analizēt bez piekļuves ārējiem servisiem.

- [expenses.csv](expenses.csv) — izdomāti izdevumi ar galveni un desmit ierakstiem; summas izmantotas ar punktu kā decimālatdalītāju, komats ir CSV lauku atdalītājs.

- [pilsetas.txt](pilsetas.txt) — piecas rindas ar Latvijas pilsētām, UTF-8; Rīga atkārtojas divreiz.
- [expenses_live_coding.csv](expenses_live_coding.csv) — saglabātā dzīvās programmēšanas versija (14 ieraksti, atkārtojumi un nederīga cena `eiriks`). Izmanto datu tīrīšanai; kanoniskā CSV kopija atbilst JSON.
- [expenses.json](expenses.json) — tie paši desmit izdomātie ieraksti kā CSV, `amount_eur` ir JSON skaitlis.
- [recipes.json](recipes.json) — trīs izdomātas receptes, vārdnīca ar sarakstu un ligzdotiem sastāvdaļu sarakstiem.

**Svarīgi:** izmanto tikai fiktīvus vai publiskus datus. Neievieto personas datus vai sensitīvus darba dokumentus. Datu failiem pievieno kodējumu, kolonnu aprakstus un avota informāciju, ja tas nav mākslīgs piemērs.

## 8. nodarbība — HTML

- [book_catalog.html](book_catalog.html) — sešas fiktīvas grāmatas, cena EUR ar punktu, kategorija un relatīva saite.
- [apartments.html](apartments.html) — pieci fiktīvi īres piedāvājumi, platība m² un cena EUR.
- [book_catalog_incomplete.html](book_catalog_incomplete.html) — seši ieraksti, divi derīgi; trūkstoši lauki, komata decimālatdalītājs un NaN.
- GitHub Pages publicētās kopijas: [katalogs](https://valrcs.github.io/Python_RTU_2026_27/datasets/book_catalog.html), [dzīvokļi](https://valrcs.github.io/Python_RTU_2026_27/datasets/apartments.html). Uzturi abas kopijas identiskas.

## 6. nodarbības papildu dati

- [products_lv.csv](products_lv.csv) — fiktīvi produkti, UTF-8, semikols un decimālkomats; 3 ieraksti, 10.60 EUR.
- [expenses_invalid.csv](expenses_invalid.csv) — 2 derīgi, 4 nederīgi ieraksti (abc, tukšs, NaN, negatīvs).
- [sales.csv](sales.csv) — ģenerēti 60 fiktīvi ieraksti; vienas preces cena EUR, ieņēmumi 372.00 EUR.
- [sample_texts](sample_texts/) — divi mākslīgi teksti; Rīga 2 un 1 rindā.
- [rainis.txt](rainis.txt), [veidenbaums.txt](veidenbaums.txt) — mācību fragmenti (līdz 80 sākuma rindām) no [2024/25 kursa datnēm](https://github.com/ValRCS/Python_RTU_2024_25/tree/main/topic_12_paths_folders_file_reading_writing). Autori Rainis un Eduards Veidenbaums, publiskā domēna literārie darbi; sākotnējais izdevums/transkripcijas avots agrākajā repozitorijā nav norādīts. Nav kritiski pārbaudīts izdevums. UTF-8.

### 8. nodarbība — papildu dati

- [book_catalog_incomplete.html](book_catalog_incomplete.html): 6 preces, 2 derīgas, 4 izlaistas.
- [riga_events.html](riga_events.html): 5 fiktīvi pasākumi, 2 bezmaksas, kopā 37.50 EUR. Atšķirīga HTML struktūra patstāvīgam darbam.

## 9. nodarbība — API

- [Uzdevumi](api_todos_sample.json): 5 fiktīvi ieraksti, 2 pabeigti lietotājam 1.
- [Receptes](api_recipes_sample.json): 6 fiktīvas receptes, 3 ar potato, salt 4.
- [Laikapstākļi](api_weather_sample.json): 4 fiktīvi mērījumi, nevis prognoze.
Identiskas kopijas docs/datasets/; avotiem līdzīgas shēmas, nav reāli API momentuzņēmumi.
