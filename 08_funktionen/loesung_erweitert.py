"""Block 8 - Funktionen, Erweiterung: filter_gerade()."""


def ist_gerade(zahl):
    return zahl % 2 == 0


def filter_gerade(zahlen):
    ergebnis = []
    for zahl in zahlen:
        if ist_gerade(zahl):
            ergebnis.append(zahl)
    return ergebnis


zahlen = [4, 12, 7, 9, 5, 6]
print("Gerade Zahlen:", filter_gerade(zahlen))
