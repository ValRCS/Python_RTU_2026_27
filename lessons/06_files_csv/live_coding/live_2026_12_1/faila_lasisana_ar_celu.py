# ar Path mēs varam pārbaudit vai fails eksistē pirms veram to vaļa
from pathlib import Path

correct_path = Path("datasets") / "pilsetas.txt"

if correct_path.exists():
    print(f"Fails {correct_path} pastāv.")
else:
    print(f"Fails {correct_path} nepastāv.")
    # varam šeit beigt programmu vai izveidot jaunu failu
    exit(1)  # beidzam programmu ar kļūdas kodu 1

# tātād šeit zinam ka fails pastāv un varam to atvērt
with open(correct_path, encoding="utf-8") as f:
    pilsetas_text = f.read()

print("Faila saturs:")
print(pilsetas_text)

# es varēju arī izmanto absoluto ceļu
absolute_path = Path(r"D:\Github\Python_RTU_2026_27\datasets\pilsetas.txt")
if absolute_path.exists():
    print(f"Fails {absolute_path} pastāv.")
else:
    print(f"Fails {absolute_path} nepastāv.")
    exit(1)  # beidzam programmu ar kļūdas kodu 1

# atkal atveram failu un nolasam saturu
with open(absolute_path, encoding="utf-8") as f:
    pilsetas_text_absolute = f.read()
# te jau fails ir ciet

print("Faila saturs (absolūtais ceļš):")
print(pilsetas_text_absolute)
# vai saturs sakrīt ar iepriekšējo?
if pilsetas_text == pilsetas_text_absolute:
    print("Saturs sakrīt ar iepriekšējo.")
else:
    print("Saturs atšķiras no iepriekšējā.")

# interesanti ka varam arī nolāsit failu pa rindām
with open(correct_path, encoding="utf-8") as f:
    pilsetas_lines = f.readlines()

# visas pilsētas ir sarakstā
print(pilsetas_lines)
# pilsētas rindas
print("Faila saturs pa rindām:")
for line in pilsetas_lines:
    print(line.strip())  # strip lai noņemtu liekās atstarpes un jaunas rindas simbolus


# ja es zinu ka no patreizējas mapes ir datasets direktorija un tajā ir pilsetas.txt fails, tad varu izmantot relatīvo ceļu
# es varu uzreiz atvērt failu ar relatīvo ceļu
with open("datasets/pilsetas.txt", encoding="utf-8") as f:
    pilsetas_text_relative = f.read()
# atkal visas pilsētas ir nolasītas
print("Faila saturs (relatīvais ceļš):")
print(pilsetas_text_relative)

# vēl mēs varam lašit failu nenolasot šo uzreiz visu saturu, bet pa rindām
# noderīgs ja jāapstrādā lieli teksta faili.
pilsetas_ar_a_burtu = []
with open("datasets/pilsetas.txt", encoding="utf-8") as f:
    for line in f: # kritiski ka mēs visu failu neolasam uzreiz, bet pa rindām
        if "a" in line.lower():  # pārbaudam vai rindā ir burts a (mazais)
            pilsetas_ar_a_burtu.append(line.strip())  # pievienojam sarakstam, noņemot liekās atstarpes un jaunas rindas simbolus

print("Pilsētas ar burtu 'a' kaut kur...:")
for city in pilsetas_ar_a_burtu:
    print(city)      