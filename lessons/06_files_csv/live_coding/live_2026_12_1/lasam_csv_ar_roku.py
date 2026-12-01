# mēs varam veikt vienkāršu csv lasīšanu bez csv moduļa, izmantojot tikai faila lasīšanu un string manipulāciju.

csv_fails = "datasets/expenses.csv"
kludu_fails = "datasets/expenses_kludas.csv"

# mēs zinam ka ir kolonnas un rindas 
# nolasīsiim to 2d masīvā

with open(csv_fails, mode="r", encoding="utf-8") as f:
    lines = f.readlines()

# pārveidojam lines uz 2d masīvu
data = [] # tipiskais paņēmies jauns tukšs saraksts (masīvs citās valodās)
for line in lines:
    row = line.strip().split(',') # problēma būtu ja ir , kaut kur pa vidu tekstā
    data.append(row)

print("CSV fails nolasīts kā 2D masīvs:")
print(data)

# ja mēs zinam ka pēdejā rinda ir cena tad varam tās iegūt un sasumēt kopā
prices = [] # atkal tukšs saraksts
with open(kludu_fails, mode="w", encoding="utf-8") as f_kludas:
    for i, row in enumerate(data):  
        # drošāk ielikt šeit try ja nu tomēr nav cena...
        try:
            price = float(row[-1])  # pēdējā kolonna ir cena
            prices.append(price)
        except (ValueError, IndexError):
            print(f"Rinda {i}: Nevarēja izšķirt šo cenu no rindas: {row}")
            f_kludas.write(f"Rinda {i}: Nevarēja izšķirt šo cenu no rindas: {row}\n")

# šeit būs visas korektās cenas, kuras varējām nolasīt
print("Cenas:")
print(prices)

# sasumējam visas cenas
total = sum(prices)
print(f"Kopējā summa: {total}")