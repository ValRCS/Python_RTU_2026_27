# nodzēsisim no datasets visus txt failus kas nesakrīt precīzi ar rainis.txt
from pathlib import Path

def delete_non_matching_txt_files(directory, reference_file="rainis.txt", dry_run=True):
    """Dzēš visus .txt failus direktorijā un apakšdirektorijās, kas nesakrīt ar reference_file."""
    reference_path = Path(directory) / reference_file
    print(f"Reference fails: {reference_path}")
    extension = reference_path.suffix  # iegūst faila paplašinājumu, piemēram, .txt
    prefix = reference_path.stem  # iegūst faila nosaukumu bez paplašinājuma
    print(f"Dzēsim visus failus ar paplašinājumu {extension}, kas nesakrīt ar {reference_file}...")
    if dry_run:
        print("Dry run: tiks parādīti faili, kas tiktu dzēsti, bet netiks dzēsti.")
    for txt_file in Path(directory).glob(f"{prefix}*{extension}"):
        if txt_file.name != reference_path.name:
            if dry_run:
                print(f"Would delete: {txt_file}")
            else:
                txt_file.unlink()  # dzēš failu
                print(f"Dzēsts: {txt_file}")

# saāksm ar dry rainis.txt zem datasets direktorijas
delete_non_matching_txt_files("datasets", reference_file="rainis.txt", dry_run=True)

# tagad jūtos gana droši lai dzēstu
delete_non_matching_txt_files("datasets", reference_file="rainis.txt", dry_run=False)
