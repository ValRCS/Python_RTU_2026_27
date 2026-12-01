# mēs varam kombinēt lasišanu un rakstīšanu, lai apstrādātu failus. 
# mēs varam atvērt potenciāli ļoti lielu failu lasīšanai, apstrādāt datus un vienlaicīgi atvērt citu failu rakstīšanai, lai saglabātu apstrādātos datus.
# vienlaicīg atvērt kādu citu failu rakstīšanai, lai saglabātu apstrādātos datus.
# ideja ejam par rindiņai lielajā failā


# atvērsim rains.txt kas ir zem datasets
# un ierakstīsim atpakāl tikai rindiņas kur ir vārds "tu" kaut kur

# with open("datasets/rainis.txt", mode="r", encoding="utf-8") as read_file:
#      with open("datasets/rainis_filtered.txt", mode="w", encoding="utf-8") as write_file:
#             for line in read_file:
#                 if "tu" in line:# šeit domajam savu logiku, kas filtrē rindiņas
#                     write_file.write(line)

# uztaisīsim funkciju no ši augšējā piemera

from pathlib import Path


def filter_lines(input_file_path, output_file_path, keyword):
    """Filtrē rindiņas no input_file_path, kurās ir keyword, un saglabā tās output_file_path."""
    with open(input_file_path, mode="r", encoding="utf-8") as read_file:
        with open(output_file_path, mode="w", encoding="utf-8") as write_file:
            for line in read_file:
                if keyword in line:
                    write_file.write(line)

input_file = "datasets/rainis.txt"
output_file = "datasets/rainis_filtered.txt"

filter_lines(input_file, output_file, "tu")

# uztaisisim palīg funkciju kas meklēs failu kaut kur direktorijā un apakšdirektorijās un filtrēs rindiņas ar atslēgas vārdu
def find_matching_files(directory, pattern="*.txt"):
    """Atrod visus failus direktorijā un apakšdirektorijās, kas atbilst pattern."""
    return list(Path(directory).rglob(pattern))

# . nozīmē pašreizējo direktoriju, kurā skripts tiek izpildīts
visi_rainis_faili = find_matching_files(".", "rainis*.txt")
print(f"Visi rainis*.txt faili datasets direktorijā un apakšdirektorijās pavisam {len(visi_rainis_faili)}:")
for txt_file in visi_rainis_faili:
    print(txt_file)

# meklēsim tikai konkrētu vārdu nevis pa vidu
# viens variants katra rinda tiek sadalīta vārdos un tad pārbaudām vai atslēgas vārds ir sarakstā
def filter_lines_exact_word(input_file_path, output_file_path, keyword):
    """Filtrē rindiņas no input_file_path, kurās ir tieši keyword kā vārds, un saglabā tās output_file_path."""
    with open(input_file_path, mode="r", encoding="utf-8") as read_file:
        with open(output_file_path, mode="w", encoding="utf-8") as write_file:
            for line in read_file:
                words = line.split()  # sadala rindu vārdos
                if keyword in words:  # pārbauda vai atslēgas vārds ir sarakstā
                    write_file.write(line)

# atrodam precīzi Tu rainis.txt failā
filter_lines_exact_word("datasets/rainis.txt", "datasets/rainis_filtered_exact.txt", "Tu")

# mēs varam arī uztaisīt funkciju kas meklēs vienu vai vairākus vārdus saturā un saglabās tikai tās rindiņas kurās ir kāds no vārdiem
def filter_lines_multiple_keywords(input_file_path, output_file_path, keywords):
    """Filtrē rindiņas no input_file_path, kurās ir kāds no keywords, un saglabā tās output_file_path.
    Arguments:
    input_file_path -- ceļš uz ievades failu
    output_file_path -- ceļš uz izvades failu, tiks izveidots ja neeksistē
    keywords -- saraksts ar atslēgas vārdiem
    """
    with open(input_file_path, mode="r", encoding="utf-8") as read_file:
        with open(output_file_path, mode="w", encoding="utf-8") as write_file:
            for line in read_file:
                if any(keyword in line for keyword in keywords):
                    write_file.write(line)

# meklēsim Tu un mēs
filter_lines_multiple_keywords("datasets/rainis.txt", 
                               "datasets/rainis_filtered_multiple.txt", 
                               ["Tu", "mēs"])

# taisam precīzu daudzu vārdu meklēšanu
def filter_lines_multiple_exact_words(input_file_path, output_file_path, keywords):
    """Filtrē rindiņas no input_file_path, kurās ir kāds no keywords kā precīzs vārds, un saglabā tās output_file_path.
    Arguments:
    input_file_path -- ceļš uz ievades failu
    output_file_path -- ceļš uz izvades failu, tiks izveidots ja neeksistē
    keywords -- saraksts ar atslēgas vārdiem
    """
    with open(input_file_path, mode="r", encoding="utf-8") as read_file:
        with open(output_file_path, mode="w", encoding="utf-8") as write_file:
            for line in read_file:
                words = line.split()  # sadala rindu vārdos
                if any(keyword in words for keyword in keywords):
                    write_file.write(line)

# atkal pārbaudam ar Tu un mēs
filter_lines_multiple_exact_words("datasets/rainis.txt", 
                                    "datasets/rainis_filtered_multiple_exact.txt", 
                                    ["Tu", "mēs"])

# varam pielikt vēl opciju ignorēt lielos un mazos burtus
def filter_lines_multiple_exact_words_case_insensitive(input_file_path, output_file_path, keywords):
    """Filtrē rindiņas no input_file_path, kurās ir kāds no keywords kā precīzs vārds, ignorējot lielos un mazos burtus, un saglabā tās output_file_path.
    Arguments:
    input_file_path -- ceļš uz ievades failu
    output_file_path -- ceļš uz izvades failu, tiks izveidots ja neeksistē
    keywords -- saraksts ar atslēgas vārdiem
    """
    keywords_lower = [keyword.lower() for keyword in keywords]  # pārveido atslēgas vārdus uz maziem burtiem
    with open(input_file_path, mode="r", encoding="utf-8") as read_file:
        with open(output_file_path, mode="w", encoding="utf-8") as write_file:
            for line in read_file:
                words = line.split()  # sadala rindu vārdos
                words_lower = [word.lower() for word in words]  # pārveido vārdus uz maziem burtiem
                if any(keyword in words_lower for keyword in keywords_lower):
                    write_file.write(line)

# pārbaudam ar Tur un  man

filter_lines_multiple_exact_words_case_insensitive("datasets/rainis.txt",
                                                   "datasets/rainis_filtered_multiple_exact_case_insensitive.txt",
                                                    ["Tur", "man"])

# mēs varam arī taisit visas iespējas vienā funkcijā un ar noklusētiem parametriem, bet tad funkcija būs ļoti gara un sarežģīta, tāpēc labāk ir taisīt vairākas mazākas funkcijas, kuras var kombinēt pēc vajadzības.
def filter_lines(input_file_path, output_file_path, keywords, exact_match=False, case_insensitive=False):
    """Filtrē rindiņas no input_file_path, kurās ir kāds no keywords, un saglabā tās output_file_path.
    Arguments:
    input_file_path -- ceļš uz ievades failu
    output_file_path -- ceļš uz izvades failu, tiks izveidots ja neeksistē
    keywords -- saraksts ar atslēgas vārdiem
    exact_match -- ja True, meklē precīzu vārdu, ja False, meklē daļu no vārda
    case_insensitive -- ja True, ignorē lielos un mazos burtus
    """
    if case_insensitive:
        keywords = [keyword.lower() for keyword in keywords]  # pārveido atslēgas vārdus uz maziem burtiem

    with open(input_file_path, mode="r", encoding="utf-8") as read_file:
        with open(output_file_path, mode="w", encoding="utf-8") as write_file:
            for line in read_file:
                words = line.split()  # sadala rindu vārdos
                if case_insensitive:
                    words = [word.lower() for word in words]  # pārveido vārdus uz maziem burtiem

                if exact_match: #precīza atslēgas vārdu meklēšana
                    if any(keyword in words for keyword in keywords):
                        write_file.write(line)
                else: # derēs arī daļēja atslēgas vārdu meklēšana, meklējam rindiņā
                    if any(keyword in line for keyword in keywords):
                        write_file.write(line)

# pamēģinam
filter_lines("datasets/rainis.txt",
             "datasets/rainis_filtered_combined.txt",
             ["Tur", "man"],
             exact_match=True,
             case_insensitive=True)