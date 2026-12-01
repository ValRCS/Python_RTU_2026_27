with open("datasets/pilsetas.txt", encoding="utf-8") as file:
    text = file.read() # šeit viss fails mums ir atmiņā kā viens liels string
# te fails ir nolasīts un sākās darbs ar datiem
print(text)
print("Rindas:", len(text.splitlines())) # saskaitam cik ir mūsu rindu sarakstā vienības
print("Vārdi neņemot vērā rindas:", len(text.split())) #šeit savukār saskaitam cik ir vārdu sarakstā vienības, šeit vārdi tiek atdalīti ar space, tab, new line