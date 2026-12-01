# mēs varam arī kaut ko pievienot jau esošam failam, izmantojot 'a' režīmu (append). 
# Tas ļauj mums pievienot jaunu saturu faila beigās, neizdzēšot esošo saturu.

# mums jau ir jauns_fails.txt, pievienosim tam jaunu rindu
# šoreiz piliksam klāt 40 * un tad laiku ar datumu
from datetime import datetime

now = datetime.now()
# formatēsim datumu un laiku kā string
timestamp = now.strftime("%Y-%m-%d %H:%M:%S")
print(f"Tagad ir: {timestamp}")

with open("jauns_fails.txt", mode="a", encoding="utf-8") as f:
    f.write(f"{'*' * 40}\n")
    f.write(f"Tagad ir: {timestamp}\n")

# ja fails neeksistē tad ar a arī tas tiks izveidots un pievienots saturs
with open("jauns_fails_neeksiste.txt", mode="a", encoding="utf-8") as f:
    f.write(f"{'*' * 40}\n")
    f.write(f"Tagad ir: {timestamp}\n")

# ja mēs vēlamies kaut ko pievienot sākumā vai pa vidu
# tad mums ir ja jāizlasa esošais saturs, jāpievieno jauns saturs un tad jāraksta atpakaļ
with open("jauns_fails.txt", mode="r", encoding="utf-8") as f:
    existing_content = f.read()

now = datetime.now()
timestamp = now.strftime("%Y-%m-%d %H:%M:%S")
new_content = f"Šis ir jauns saturs, kas tiks pievienots sākumā. \n{timestamp}\n{existing_content}"

with open("jauns_fails.txt", mode="w", encoding="utf-8") as f:
    f.write(new_content)