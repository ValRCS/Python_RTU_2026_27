# Sāksim stāstu ar to kur atrodamies 
# Path mums palīdzēs atrast mūsu ceļus un failus, kurus mēs izmantojam programmā.
# vispirms importēsim Path no pathlib, lai strādātu ar failu ceļiem
from pathlib import Path

# Path mums ļaus veikt dažādas darbības ar failiem un direktorijām, piemēram, pārbaudīt, 
# vai fails pastāv, izveidot jaunas direktorijas, un daudz ko citu.
# Path priekšrocība strādas dažādās operētājsistēmās, jo tas automātiski pielāgo ceļus atbilstoši sistēmai, kurā programma tiek izpildīta.

# sākam ar darba mapi
working_dir = Path.cwd()
print(f"Darba mape: {working_dir}")
work_path = Path("datasets") / "pilsētas.txt"
# D:\Github\Python_RTU_2026_27\datasets\pilsetas.txt - absolutāis bet tikai manam datoram
# Relatīvais datasets\pilsetas.txt - jo atkarīgs kur esam

print("Relatīvais ceļš:", work_path)
print("Absolūtais ceļš:", work_path.resolve())

# es varu arī pārbaudīt vai fails pastāv
if work_path.exists():
    print(f"Fails {work_path} pastāv.")
else:
    print(f"Fails {work_path} nepastāv.")

# aha tātad kļūd jo mums nav garumzīmes īstajā faila nosaukuma
# taisam no jauna
correct_path = Path("datasets") / "pilsetas.txt"
if correct_path.exists():
    print(f"Fails {correct_path} pastāv.")
else:
    print(f"Fails {correct_path} nepastāv.")

# kā būtu ar visu .txt failu sarakstu no datasets direktorijas?
visi_txt_faili = list(Path("datasets").glob("*.txt"))
print(f"Visi .txt faili datasets direktorijā pavisam {len(visi_txt_faili)}:")
for txt_file in visi_txt_faili:
    print(txt_file)

print("*"*40)
# ir rglob komanda, kas meklē arī apakšdirektorijās
visi_txt_faili_rglob = list(Path("datasets").rglob("*.txt"))
print(f"Visi .txt faili datasets direktorijā un apakšdirektorijās pavisam {len(visi_txt_faili_rglob)}:")
for txt_file in visi_txt_faili_rglob:
    print(txt_file)

# viena problēma ar Windows ir ka lieto \ ceļos
# ieteikums ja pastos ko iekša tad lietojam r - strings , raw strings
cels = r"D:\Github\Python_RTU_2026_27\datasets\pilsetas.txt"
# bez r man būtu jāizmanto dubultās slīpsvītras \\ lai norādītu ceļu
ari_cels = "D:\\Github\\Python_RTU_2026_27\\datasets\\pilsetas.txt"