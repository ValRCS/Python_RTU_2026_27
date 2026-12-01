from pathlib import Path

def filter_lines(source, destination, keyword):
    if Path(source).resolve() == Path(destination).resolve() or (
        Path(destination).exists() and Path(source).samefile(destination)
    ):
        raise ValueError("Avota un rezultāta fails nedrīkst sakrist")
    count = 0 # vairak statistika, cik rindas ir atlasītas
    with open(source, encoding="utf-8") as src:
        with open(destination, mode="w", encoding="utf-8") as dst:
            # te ir abi atvērti faili
            for line in src:
                if keyword.lower() in line.lower(): #šeit var domāt sarežģitāku filtru
                    dst.write(line)
                    count += 1
        # te rakstāmais ir automātiskiaizvērts
    # te lasāmais ir automātiski aizvērts
    return count

# izveidoju output mapi, jā tā neeksistē, tad izveidoju
Path("output").mkdir(exist_ok=True)
count = filter_lines("datasets/pilsetas.txt", "output/riga.txt", "Rīga")
print("Atlasītas rindas:", count)