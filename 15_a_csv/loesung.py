"""Block 15a - CSV-Dateien."""

import csv

with open("personen.csv", "w", newline="", encoding="utf-8") as datei:
    schreiber = csv.writer(datei)
    schreiber.writerow(["name", "alter", "stadt"])
    schreiber.writerow(["Anna", 23, "Hamburg"])
    schreiber.writerow(["Ben", 31, "Berlin"])
    schreiber.writerow(["David", 45, "Köln"])

with open("personen.csv", "r", newline="", encoding="utf-8") as datei:
    leser = csv.reader(datei)
    for zeile in leser:
        print(zeile)

with open("personen.csv", "r", newline="", encoding="utf-8") as datei:
    leser = csv.DictReader(datei)
    for zeile in leser:
        print(f"{zeile['name']} ist {zeile['alter']} Jahre alt und wohnt in {zeile['stadt']}")


def durchschnittsalter(pfad):
    with open(pfad, "r", newline="", encoding="utf-8") as datei:
        leser = csv.DictReader(datei)
        summe = 0
        anzahl = 0
        for zeile in leser:
            summe += int(zeile["alter"])
            anzahl += 1
    return summe / anzahl


print("Durchschnittsalter:", durchschnittsalter("personen.csv"))

with open("personen.csv", "a", newline="", encoding="utf-8") as datei:
    felder = ["name", "alter", "stadt"]
    schreiber = csv.DictWriter(datei, fieldnames=felder)
    schreiber.writerow({"name": "Clara", "alter": 27, "stadt": "München"})
