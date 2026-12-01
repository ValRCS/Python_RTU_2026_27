# failam nav jābūt ar .txt
# ļoti daudzi faili ir tekst faili bet ar citu
# piemēram
# md - markdown fails
# csv - comma separated values
# json - JavaScript Object Notation
# xml - eXtensible Markup Language
# html - HyperText Markup Language
# py - Python fails
# c - C valodas fails
# principā visu programmu pirmkods ir teksts, bet ar dažādiem paplašinājumiem

cels = r"D:\Github\Python_RTU_2026_27\lessons\01_getting_started\hello.py"
with open(cels, encoding="utf-8") as f:
    hello_text = f.read()

print("Faila saturs:")
print(hello_text)

# teorētiski ir pat iespējams izpildīt šādu kodu bet tas nav ieteicams, jo var būt drošības riski
# labāk būtu izmantot importēšanu, ja nepieciešams izmantot funkcijas no cita faila