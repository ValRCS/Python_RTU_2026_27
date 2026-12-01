# 6. nodarbība — patstāvīgais darbs (20:20–21:05)

Atver repozitorija sakni VS Code. [Dati](../../datasets/README.md); raksti tikai output/ mapē. [Sākuma fails](starter.py) ir brīvprātīgs.

## Ja nav klonēta repozitorija

Git nav obligāts. Lejupielādē [pilsetas.txt](https://raw.githubusercontent.com/ValRCS/Python_RTU_2026_27/main/datasets/pilsetas.txt) · [expenses.csv](https://raw.githubusercontent.com/ValRCS/Python_RTU_2026_27/main/datasets/expenses.csv). Ja pārlūks rāda saturu, nospied Ctrl+S (macOS Cmd+S) vai izmanto «Saglabāt saiti kā…». Saglabā oriģinālos nosaukumus (bez papildu .txt vai .html). Izveido mapi `python_06` un tajā `datasets`, ievieto datu failus apakšmapē. VS Code atver `python_06` ar File → Open Folder; savu `uzdevumi.py` saglabā šajā mapē un palaid no tās terminālī. Izvades mapi izveido programma. Papildu failu saites ir [bonus.md](bonus.md).

| Uzdevums | Darbs | Sagaidāms |
|---|---|---|
| 6.1 (10 min) | Nolasi [pilsetas.txt](https://raw.githubusercontent.com/ValRCS/Python_RTU_2026_27/main/datasets/pilsetas.txt), saskaiti rindas un vārdus | 5, 5 |
| 6.2 (10 min) | No [pilsetas.txt](https://raw.githubusercontent.com/ValRCS/Python_RTU_2026_27/main/datasets/pilsetas.txt) atlasi Rīgu neatkarīgi no reģistra, saglabā output/riga.txt | 2 rindas |
| 6.3 (15 min) | [expenses.csv](https://raw.githubusercontent.com/ValRCS/Python_RTU_2026_27/main/datasets/expenses.csv): ierakstu skaits un summa, izmantojot ciklu | 10, 35.00 EUR |
| 6.4 (10 min) | [expenses.csv](https://raw.githubusercontent.com/ValRCS/Python_RTU_2026_27/main/datasets/expenses.csv): summas pa kategorijām ar dict.get | food 13.50, transport 3.00, books 15.60, household 2.90 |

Ātrākajiem [6.5–6.15](bonus.md). [Risinājumi](solutions.py) un [papildu risinājumi](bonus_solutions.py) pēc mēģinājuma. [Interaktīvā lapa](https://valrcs.github.io/Python_RTU_2026_27/lessons/06-files-csv/#prakse).

Pārbaudi arī tukšu datni; neizmanto avotu kā izvades ceļu. Pasniedzēja testi: `python -m unittest discover -s exercises/06_files_csv -p "test_*.py" -v`.
