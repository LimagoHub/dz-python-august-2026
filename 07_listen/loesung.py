"""Block 7 - Listen."""

namen = ["Anna", "Ben", "Clara", "Tom"]

print("Erster Name:", namen[0])
print("Letzter Name:", namen[-1])

for name in namen:
    print(name)

print("Anzahl Namen:", len(namen))

namen.append("Lea")
print(namen)

zahlen = [4, 12, 7, 9, 5]

summe = 0
for zahl in zahlen:
    summe += zahl
print("Summe der Zahlen:", summe)
