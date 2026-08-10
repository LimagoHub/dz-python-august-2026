"""Block 15 - Dateien lesen und schreiben."""

with open("notizen.txt", "w", encoding="utf-8") as datei:
    datei.write("Erste Notiz\n")
    datei.write("Zweite Notiz\n")
    datei.write("Dritte Notiz\n")

with open("notizen.txt", "r", encoding="utf-8") as datei:
    inhalt = datei.read()
print(inhalt)

with open("notizen.txt", "r", encoding="utf-8") as datei:
    for nummer, zeile in enumerate(datei, start=1):
        print(f"{nummer}: {zeile.strip()}")

with open("notizen.txt", "a", encoding="utf-8") as datei:
    datei.write("Vierte Notiz\n")

with open("notizen.txt", "r", encoding="utf-8") as datei:
    print(datei.read())


def lese_datei_sicher(pfad):
    try:
        with open(pfad, "r", encoding="utf-8") as datei:
            return datei.read()
    except FileNotFoundError:
        print(f"Datei '{pfad}' wurde nicht gefunden.")
        return None


print(lese_datei_sicher("gibt_es_nicht.txt"))
