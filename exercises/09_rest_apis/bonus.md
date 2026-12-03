# B un C līmenis

B: atlasi receptes ar gatavošanas laiku ≤20 min (4), aprēķini vidējo laiku (20.8333 min), biežāko sastāvdaļu (salt, 4), sakārto pēc rating, izveido meklēšanas funkciju un testē tukšu meklējumu. Pēc izvēles uzzīmē joslu diagrammu.

C: [Open-Meteo](https://open-meteo.com/en/docs) — izvēlies Rīgu, Liepāju vai Daugavpili, iegūsti hourly.time un hourly.temperature_2m, pārbaudi vienādus garumus, izlaid null, saglabā CSV un uzzīmē grafiku. Fiktīvā parauga min/max/vidējā vērtība: -2 / 4 / 1 °C. Dzīvā prognoze atšķiras. Norādi datu avotu un saņemšanas laiku.

Papildu: salīdzini DummyJSON total ar len(recipes); izmēģini limit=2, skip=0 un skip=2, bez neierobežota cikla. Autentifikāciju praktizē tikai ar fiktīviem galveņu datiem; dzīvs AI API ir brīvprātīgs un var maksāt.
