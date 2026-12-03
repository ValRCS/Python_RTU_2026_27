# Pasniedzējam: Paredzi augstāko temperatūru; salīdzini līniju grafiku ar kategoriju stabiņiem.
import matplotlib.pyplot as plt

days = ["Pr", "Ot", "Tr", "Ce"]
temperatures = [2, 5, 3, 8]
plt.plot(days, temperatures, marker="o")
plt.title("Temperatūra")
plt.ylabel("°C")
plt.tight_layout()
plt.show()

plt.figure()
plt.bar(["Rīga", "Cēsis", "Liepāja"], [4, 7, 5])
plt.ylabel("Novērojumu skaits")
plt.tight_layout()
plt.show()
