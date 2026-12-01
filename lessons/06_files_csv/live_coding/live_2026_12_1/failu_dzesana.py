# mēs varam arī failus dzēst, izmantojot Path objektu un tā metodi unlink().
# ar šo skriptu mēs atradīsim visus .txt failus patreizēja mapē
# un piedāvāsim iespēju tos dzest, ja lietotājs to apstiprina.
from pathlib import Path

jauns_text_files = list(Path.cwd().glob("jauns*.txt"))

# print the names
print("Atrasti šādi .txt faili:")
for file in jauns_text_files:
    print(file.name)

# vai vēlamies dzēst visus atrastos failus?
choice = input("BĪSTAMI Vai vēlaties dzēst visus šos failus? (y/n): ")
if choice.lower() == 'y':
    for file in jauns_text_files:
        file.unlink()  # dzēš failu
        print(f"Dzēsts: {file.name}")