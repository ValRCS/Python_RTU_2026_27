# Te mēs runāsim par JSON datu formātu
print("TE būs par JSON datu formātu")

# JSON (JavaScript Object Notation) ir viegls datu apmaiņas formāts, kas ir viegli lasāms un rakstāms cilvēkiem, kā arī viegli parsējams un ģenerējams mašīnām. Tas tiek plaši izmantots tīmekļa lietojumprogrammās datu pārsūtīšanai starp klientu un serveri.
# tātad mums datasets\expenses.json stāv json fails

# apskatīsim kā izskatās JSON fails
# vispirms jāsaprot ka tas ir tikai teksts
with open("datasets/expenses.json", "r", encoding="utf-8") as f:
    json_text = f.read()

# pirmie 100 simboli no JSON faila
print("Pirmie 100 simboli no JSON faila:")
print(json_text[:100])

# tātad json_text ir string
print(f"json_text ir {type(json_text)}")

# lai izmantotu efektīgi JSON ir japarse json_text uz Python datu struktūru
import json # standarta bibliotēka json

# varam pārvēst json_text uz Python datu struktūru
data = json.loads(json_text)

# kāds būs data tips? tas var būt dict vai list atkarībā no JSON faila struktūras
print(f"data ir {type(data)}")
# cik ierakstu mums ir?
print(f"data satur {len(data)} ierakstus")
# kāds ir pirmais ieraksts?
print("Pirmais ieraksts:")
print(data[0])  # pieņemot, ka data ir saraksts (list)
# datu tips pirmajam ierakstam
print(f"Pirmais ieraksts ir {type(data[0])}")