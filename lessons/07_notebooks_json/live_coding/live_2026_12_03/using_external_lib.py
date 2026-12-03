# Ir daudz interesantu bibliotēku, kuras var izmantot Python programmēšanā. 
# Šajā failā mēs apskatīsim, kā uzstādīt un tad izmantot ārejo bibliotek
# ir tāda bilbioteka kā tqdm kas ļau rādit progresa joslu,
#  kad tiek veikta kāda ilgstoša darbība.

# es importētu tqdm šādi
print("Mēģināsim izmantot ārejo biblioteku tqdm")
from tqdm import tqdm

print("Tad mēs varam izmantot tqdm, lai rādītu progresa joslu")

total = 0
for i in tqdm(range(10_000_000)):
    total += i
print("Kopējā summa ir:", total)

# uzģenerāsim 1_000_000 nejaušu skaitļu sarakstu
import random
random_numbers = []
for _ in tqdm(range(1_000_000)):
    random_numbers.append(random.randint(1, 100))

print("Pirmie 10 nejaušie skaitļi:", random_numbers[:10])