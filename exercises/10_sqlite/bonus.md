# B un C — papildu uzdevumi
- B1. Importē [JSON](../../datasets/api_todos_sample.json) ar json.load un executemany. Pēc atkārtota importa sagaidi 5 ierakstus, nepārrakstot labojumus. [Atsauce](../../lessons/10_sqlite/10_import_json.py).
- B2. Importē [expenses.csv](../../datasets/expenses.csv). Nederīgas amount_eur vērtības (piem., eiriks) reģistrē un izlaid; summām lieto centus vai Decimal. Nepazaudē kļūdainās rindas klusējot.
- B3. Grupē pēc user_id: 1 → 3 uzdevumi, 2 pabeigti; 2 → 2 uzdevumi, 1 pabeigts.
- B4. Izveido users un tasks ar ārējo atslēgu, aktivizē PRAGMA foreign_keys=ON, parādi JOIN un lietotāju bez uzdevumiem ar LEFT JOIN.
- B5. Izveido funkciju, kas atgriež nepabeigtos uzdevumus; uzraksti unittest ar :memory: datubāzi.
- C. Izveido CLI izvēlni: apskatīt, pievienot, pabeigt, dzēst, statistika, iziet. Pārbaudi nederīgu ID, tukšu nosaukumu un saglabāšanu pēc programmas pārstartēšanas. [Atsauces programma](../../lessons/10_sqlite/13_task_manager.py).
