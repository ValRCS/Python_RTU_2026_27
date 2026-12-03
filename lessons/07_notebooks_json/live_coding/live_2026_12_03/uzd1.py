# vispirms importējam standarta json moduli
import json #json importam no json fail un eksportam uz json failu

# tad standarta bibliotēku pathlib, lai strādātu ar failu ceļiem
from pathlib import Path # mums nevajag visu pathlib, tikai Path klasi
# šeit mēs to Path izmantosim lai uztaisītu output mapi, ja tā neeksistē

books = [
    {"title": "Mazais princis", "author": "A. de Sent-Ekziperī", "year": 1943, "read": True},
    {"title": "Hobits", "author": "Dž. R. R. Tolkīns", "year": 1937, "read": False},
    {"title": "Mērnieku laiki", "author": "Kaudzītes", "year": 1879, "read": True},
]
# uztaisīsim output mapi, ja tā neeksistē
# šis ir relatīvais ceļš, tas nozīmē, ka output mape tiks izveidota tajā pašā mapē, kur atrodas šis skripts
Path("output").mkdir(exist_ok=True) # neko nedarīt, ja mape jau eksistē
# savukārt, ja mēs gribētu uztaisīt output mapi absolūtajā ceļā, piemēram, d:/mape/output, tad mēs varam izmantot šādu ceļu
#  piemēram, d:/mape/output, tad mēs varam izmantot šādu ceļu
# Path("d:/mape").mkdir(exist_ok=True)

# atveram teksta failu rakstīšanai (mode="w") un ar UTF-8 kodējumu
with open("output/books.json", mode="w", encoding="utf-8") as file:
    # json.dump(books, file, ensure_ascii=False, indent=2) 
    #  # saglabājam books sarakstu JSON formātā failā, ar unikodēšanu un skaistu formatējumu (indent=2)
    json.dump(books, file, ensure_ascii=False, indent=2)

# uzreiz atveram failu lasīšanai (mode="r" pēc noklusējuma) un ar UTF-8 kodējumu
with open("output/books.json", encoding="utf-8") as file:
    restored = json.load(file)

# pārbaudīsim vai restored ir vienāds ar sākotnējo books
# pāradīsies kļūda, ja restored nav vienāds ar sākotnējo books
assert restored == books, "Restored data is not the same as original books data"
# visbeidzot izdrukājam cik grāmatu ir atjaunotajos datos
print(f"Number of books in the restored data: {len(restored)}")