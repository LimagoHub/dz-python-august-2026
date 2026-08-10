"""Block 8 - Funktionen."""


def ist_gerade(zahl):
    return zahl % 2 == 0


def summe(zahlen):
    ergebnis = 0
    for zahl in zahlen:
        ergebnis += zahl
    return ergebnis


def groesste(zahlen):
    maximum = zahlen[0]
    for zahl in zahlen:
        if zahl > maximum:
            maximum = zahl
    return maximum


def begruessung(name, hoeflich=True):
    if hoeflich:
        return f"Guten Tag, {name}!"
    return f"Hi {name}!"


def zeige_zahlen(zahlen):
    for zahl in zahlen:
        print(zahl)


def spaeter_fertig():
    pass


print("ist_gerade(4):", ist_gerade(4))
print("ist_gerade(7):", ist_gerade(7))

zahlen = [4, 12, 7, 9, 5]
print("Summe:", summe(zahlen))
print("Größte Zahl:", groesste(zahlen))

print(begruessung("Anna"))
print(begruessung("Ben", hoeflich=False))

print(zeige_zahlen(zahlen))

spaeter_fertig()
