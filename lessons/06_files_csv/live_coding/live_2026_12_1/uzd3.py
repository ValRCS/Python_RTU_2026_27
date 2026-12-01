import csv # ši bibliotēka nāk līdz ar Python, tā ir standarta bibliotēka, nav jāinstalē

with open("datasets/expenses.csv", encoding="utf-8", newline="") as file:
    rows = list(csv.DictReader(file))

# tātad rows būs saraksts ar vārdnīcām, kur katra vārdnīca ir viena rinda no csv faila, un atslēgas ir kolonu nosaukumi
# izdrukājam pirmās 3 rindas
print("Pirmās 3 rindas:")
for row in rows[:3]:
    print(row)

# total = sum(float(row["amount_eur"]) for row in rows)
# summesim nedaudz lēnāk rēķinots ka var būt divu veidu kļūdas, ja pēdējā kolonna nav skaitlis
total = 0.0
for i, row in enumerate(rows, start=2): # start=2 jo pirma rinda ir header, bet enumerate sākas ar 0
    try:
        total += float(row["amount_eur"]) # ja nebūtu garantēta kolonnas nosaukuma,tad get varētu izmantot, bet tad būtu jādomā ko darīt ja nav šīs kolonnas
    except ValueError:
        print(f"Rinda {i}: Nevarēja izšķirt šo cenu no rindas: {row}")
        # te varēja arī glabāt kļudas failā
print(len(rows), f"{total:.2f} EUR")