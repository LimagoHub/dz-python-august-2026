"""Block 15a - CSV-Dateien, Erweiterung: nach Stadt filtern."""

import csv


def filtere_nach_stadt(pfad, stadt):
    ergebnis = []
    with open(pfad, "r", newline="", encoding="utf-8") as datei:
        leser = csv.DictReader(datei)
        for zeile in leser:
            if zeile["stadt"] == stadt:
                ergebnis.append(zeile)
    return ergebnis


for person in filtere_nach_stadt("personen.csv", "Hamburg"):
    print(person)
