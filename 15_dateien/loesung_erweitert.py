"""Block 15 - Dateien, Erweiterung: Woerter zaehlen."""


def zaehle_woerter(pfad):
    with open(pfad, "r", encoding="utf-8") as datei:
        anzahl = 0
        for zeile in datei:
            anzahl += len(zeile.split())
    return anzahl


print(zaehle_woerter("notizen.txt"))
