# Pasniedzējam: Salīdzini interpretatora ceļu terminālī un notebook. Ja imports neizdodas, pārbaudi vidi.
import sys
from pathlib import Path

print("Python:", sys.version)
print("Interpretators:", sys.executable)
print("Darba mape:", Path.cwd())
try:
    import matplotlib
except ModuleNotFoundError as error:
    print("Importēšana neizdevās:", error)
    print("Terminālī: python -m pip show matplotlib")
else:
    print("Matplotlib:", matplotlib.__version__, matplotlib.__file__)
