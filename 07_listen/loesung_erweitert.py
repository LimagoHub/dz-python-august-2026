"""Block 7 - Listen, Erweiterung: groesste Zahl ohne max()."""

zahlen = [4, 12, 7, 9, 5]

groesste = zahlen[0]
for zahl in zahlen:
    if zahl > groesste:
        groesste = zahl

print("Größte Zahl:", groesste)
