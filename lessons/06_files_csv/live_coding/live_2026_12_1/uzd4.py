import csv

def expense_summary(path, category_col="category", amount_col="amount_eur"):
    totals = {} # te būs vārdnīca, kur atslēgas ir kategorijas un vērtības ir summas
    with open(path, encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            category = row[category_col]
            try:
                amount = float(row[amount_col])
            except ValueError:
                print(f"Nevarēja izšķirt šo cenu no rindas: {row}")
                continue # ejam uz nākamo rindu, jo šī rinda ir nederīga
            # nākošā rinda mēģinam dabūt summu šai kategorijai, ja nav tad default ir 0.0
            totals[category] = totals.get(category, 0.0) + amount
    return totals

## TODO  make a function to print totals
def print_totals(totals):
    for category, amount in sorted(totals.items()):
        print(f"{category}: {amount:.2f} EUR")
    print(f"Kopā: {sum(totals.values()):.2f} EUR")

if __name__ == "__main__":
    totals = expense_summary("datasets/expenses.csv")
    print_totals(totals)
    # es varētu arī rezulta'tus saglabāt failā, bet šeit es tikai izdrukāju uz ekrāna
    totals_two = expense_summary("datasets/expenses_two.csv", category_col="kategorija", amount_col="cena")
    print_totals(totals_two)
    # assert abs(sum(totals.values()) - 35.0) < 1e-9