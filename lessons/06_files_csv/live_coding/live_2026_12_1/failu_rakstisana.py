# lai rakstītu failui mums vienkārši jāatver fails rakstīšanas režīmā, 
# izmantojot open() funkciju ar 'w' parametru. 
# Ja fails jau pastāv, tas tiks pārrakstīts, ja ne, tas tiks izveidots.
# Šeit ir piemērs, kā rakstīt datus failā:

# nebūs korekti latviešu valodā, jo rakstīsim failā, bet faila kodējums ir UTF-8, tāpēc var būt problēmas ar garumzīmēm
# with open("jauns_fails.txt", mode="w") as f:
#     f.write("Sveiki, pasaule!\n")
#     f.write("Šis ir otrais teikums.\n")

# korekti būtu izmantot UTF-8 kodējumu, lai rakstītu latviešu valodā ar garumzīmēm
with open("jauns_fails.txt", mode="w", encoding="utf-8") as f:
    f.write("Sveiki, pasaule!\n")
    f.write("Šis ir otrais teikums.\n")
    f.write("Šeit ir trešais teikums ar garumzīmēm: ā, ē, ī, ū, š, ž.\n")

# je es negrib parraksti pāri tad varu vispirms pārbaudīt vai fails pastāv un tad izvēlēties vai pārrakstīt vai pievienot
from pathlib import Path
faila_cels = Path("jauns_fails.txt")
# vai eksistē fails
if faila_cels.exists():
    print(f"Fails {faila_cels} jau pastāv. Vai vēlies to pārrakstīt? (jā/nē)")
    atbilde = input().strip().lower()
    if atbilde == "jā":
        with open(faila_cels, mode="w", encoding="utf-8") as f:
            f.write("Fails tika pārrakstīts.\n")
    else: #nē un jebkāda cita atbilde
        print("Fails netika pārrakstīts.")
else:
    with open(faila_cels, mode="w", encoding="utf-8") as f:
        f.write("Fails tika izveidots.\n")