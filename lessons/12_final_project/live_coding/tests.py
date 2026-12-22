# maza pārbaude
print("Viss strādā!")
# izdrukāsim mūsu datora specifikāciju
# sākam ar datumu
from datetime import datetime
print("Datums un laiks:", datetime.now())

# es vēlos arī nedēļas dienu, mēnesi un gadu izdrukāt atsevišķi
print("Nedēļas diena:", datetime.now().strftime("%A"))
print("Mēnesis:", datetime.now().strftime("%B"))
print("Gads:", datetime.now().strftime("%Y"))

# uzrakstīsim funkciju kas parāda nedēļas dienu latviski
def get_weekday_in_latvian():
    weekday = datetime.now().strftime("%A")
    # izveidojam vārdnīcu ar nedēļas dienām latviski
    weekdays = {
        "Monday": "Pirmdiena",
        "Tuesday": "Otrdiena",
        "Wednesday": "Trešdiena",
        "Thursday": "Ceturtdiena",
        "Friday": "Piektdiena",
        "Saturday": "Sestdiena",
        "Sunday": "Svētdiena"
    }
    return weekdays.get(weekday, weekday) # nozīmē ka ja nedēļas diena nav vārdnīcā, tad atgriežam angļu valodas nosaukumu

print("Nedēļas diena latviski:", get_weekday_in_latvian())

import platform

import psutil

# izdrukājam Python versiju
print("Python versija:", platform.python_version())

# alternatīva Python versijas izdrukāšanai būt izmantot sys moduli
import sys
print("Python versija (no sys moduļa):", sys.version)

# izdrukājam operētājsistēmu
print("Operētājsistēma:", platform.system())

# izdrukājam procesoru
print("Procesors:", platform.processor())

# izdrukājam RAM lielumu
print("RAM lielums:", psutil.virtual_memory().total / (1024 ** 3), "GB")

# izdrukājam diska lielumu
print("Diska lielums:", psutil.disk_usage('/').total / (1024 **3), "GB")

# cik brīvas vietas ir diskā
print("Brīvas vietas diskā:", psutil.disk_usage('/').free / (1024 ** 3), "GB")

