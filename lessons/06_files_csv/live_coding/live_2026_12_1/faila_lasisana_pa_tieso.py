# sāksim ar neliela lokāla faila lasīšana
# visvieglāk ir ja fails ir tajā pat mapē kur mūsu skripts, tad varam izmantot relatīvo ceļu

# ja man šajā pat mapē ir suns.txt tad to ir ļoti viegli atvērt un izlasīt

# sāksim ar vienkāršako variantu kas īsti labi nestrādās

with open("suns.txt") as f:
    raw_text = f.read()
    # šeit fails ir atvērts
# šeit fails ir automātiski aizvērts, jo izmantojām with open

print("Faila saturs:")
print(raw_text)

# lai nolasītu latviešu valodas simbolus, mums jānorāda encoding
with open("suns.txt", encoding="utf-8") as f:
    latvian_text = f.read()
    # šeit fails ir atvērts
# šeit fails ir automātiski aizvērts, jo izmantojām with open

print("Faila saturs (latviešu):")
print(latvian_text)
