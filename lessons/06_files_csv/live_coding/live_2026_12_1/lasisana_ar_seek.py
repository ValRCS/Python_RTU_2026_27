# retāk par pilnu lasīšanu ir daļēja lasīšana ar seek
with open("datasets/alfabets.txt", encoding="utf-8") as f:
    viss_alfabets = f.read()
    # otreiz nav ko lasīt , jo lasīšana jau ir notikusi līdz galam
    vai_otrs_alfabets = f.read()  # šeit jau vairs nav ko lasīt, jo fails ir izlasīts līdz galam
    # bet fails ir vēl atvērts, tāpēc varam izmantot seek lai pārvietotos uz sākumu un nolasītu vēlreiz
    f.seek(0)  # pārvietojam faila rādītāju - adatu platei...
    # lasam 6 burtus
    pirmie_sesi_burti = f.read(6)
    # vēl 5 burti
    nakamie_pieci_burti = f.read(5)
# aizveram failu
print("Viss alfabēts:", viss_alfabets)
# cik burti?
print("Burtu skaits:", len(viss_alfabets))
print("Vai otrs alfabēts ir nolasīts?", vai_otrs_alfabets)

# otrs būs tukšs
print("Otrs alfabēts:", vai_otrs_alfabets)

# pirmie 6 burti
print("Pirmie 6 burti:", pirmie_sesi_burti)
# nākamie 5 burti
print("Nākamie 5 burti:", nakamie_pieci_burti)