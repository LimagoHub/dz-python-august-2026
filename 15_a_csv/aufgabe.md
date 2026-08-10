# Block 15a – CSV-Dateien

## Ziel

Ihr lernt, wie man mit dem eingebauten `csv`-Modul strukturierte
Tabellendaten (Zeilen mit mehreren Spalten) liest und schreibt – als
Aufbau auf Block 15 (Dateien) und Block 11 (Dictionaries).

## Ausgangslage

Ihr habt Block 15 (Dateien lesen/schreiben) und Block 11
(Dictionaries) abgeschlossen. Ihr habt die Datei `vorlage.py` aus
diesem Ordner.

## Hintergrund

### 1. Was ist CSV?

CSV steht für *Comma-Separated Values*. Jede Zeile einer CSV-Datei
entspricht einer Tabellenzeile, die einzelnen Spaltenwerte sind durch
Komma getrennt. Meist ist die erste Zeile eine Kopfzeile mit den
Spaltennamen:

```
name,alter,stadt
Anna,23,Hamburg
Ben,31,Berlin
```

### 2. Schreiben mit csv.writer

```python
import csv

with open("personen.csv", "w", newline="", encoding="utf-8") as datei:
    schreiber = csv.writer(datei)
    schreiber.writerow(["name", "alter", "stadt"])   # Kopfzeile
    schreiber.writerow(["Anna", 23, "Hamburg"])
    schreiber.writerow(["Ben", 31, "Berlin"])
```

`newline=""` bei `open()` ist bei CSV-Dateien wichtig – ohne dieses
Argument fügt Windows sonst zusätzliche Leerzeilen ein.

### 3. Lesen mit csv.reader

`csv.reader` liefert jede Zeile als **Liste von Strings** (auch Zahlen
kommen als Text zurück!):

```python
with open("personen.csv", "r", newline="", encoding="utf-8") as datei:
    leser = csv.reader(datei)
    for zeile in leser:
        print(zeile)   # z.B. ['Anna', '23', 'Hamburg']
```

### 4. Komfortabler: csv.DictReader

`csv.DictReader` nutzt automatisch die erste Zeile als Kopfzeile und
liefert jede weitere Zeile als **Dictionary** – genau das, was ihr aus
Block 11 kennt:

```python
with open("personen.csv", "r", newline="", encoding="utf-8") as datei:
    leser = csv.DictReader(datei)
    for zeile in leser:
        print(zeile["name"], zeile["alter"])
```

### 5. Komfortabler schreiben: csv.DictWriter

```python
with open("personen.csv", "a", newline="", encoding="utf-8") as datei:
    felder = ["name", "alter", "stadt"]
    schreiber = csv.DictWriter(datei, fieldnames=felder)
    schreiber.writerow({"name": "Clara", "alter": 27, "stadt": "München"})
```

`writeheader()` schreibt die Kopfzeile – das macht ihr nur **einmal**
beim Anlegen der Datei, nicht beim Anhängen (`"a"`) weiterer Zeilen!

## Pflichtteil

1. Schreibt mit `csv.writer` eine Datei `personen.csv`: Kopfzeile
   `name,alter,stadt` und mindestens drei Datenzeilen.
2. Lest die Datei mit `csv.reader` und gebt jede Zeile (als Liste) aus.
3. Lest die Datei erneut mit `csv.DictReader` und gebt für jede Person
   einen Satz wie `"Anna ist 23 Jahre alt und wohnt in Hamburg"` aus.
4. Schreibt eine Funktion `durchschnittsalter(pfad)`, die die Datei mit
   `csv.DictReader` einliest und das durchschnittliche Alter aller
   Personen zurückgibt. **Achtung:** Werte aus einer CSV-Datei sind
   immer Strings – wandelt das Alter mit `int()` um, bevor ihr damit
   rechnet.
5. Hängt mit `csv.DictWriter` (Modus `"a"`, **ohne** erneutes
   `writeheader()`) eine weitere Person an `personen.csv` an.

## Erwartete Ausgabe (Beispiel)

```
['name', 'alter', 'stadt']
['Anna', '23', 'Hamburg']
['Ben', '31', 'Berlin']
['David', '45', 'Köln']
Anna ist 23 Jahre alt und wohnt in Hamburg
Ben ist 31 Jahre alt und wohnt in Berlin
David ist 45 Jahre alt und wohnt in Köln
Durchschnittsalter: 33.0
```

(Nach Aufgabe 5 enthält `personen.csv` zusätzlich die angehängte
Person – prüft das, indem ihr die Datei öffnet oder erneut einlest.)

## Erweiterung

Schreibt eine Funktion `filtere_nach_stadt(pfad, stadt)`, die alle
Personen aus einer bestimmten Stadt als Liste von Dictionaries
zurückgibt (mit `csv.DictReader` einlesen und mit einer `for`-Schleife
+ `if` filtern).
