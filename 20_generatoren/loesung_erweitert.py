"""Block 20 - Erweiterung: unendlicher Generator."""


def zaehler_ab(start):
    zahl = start
    while True:
        yield zahl
        zahl += 1


for i, wert in enumerate(zaehler_ab(1)):
    if i >= 5:
        break
    print(wert)
