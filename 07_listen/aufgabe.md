# Block 7 – Listen

## Ziel

Ihr lernt die grundlegende Datenstruktur `list` kennen: Listen anlegen,
per Index zugreifen, iterieren und mit Methoden wie `append()`
verändern.

## Ausgangslage

Ihr habt Block 5 (Schleifen) abgeschlossen und wisst, wie man mit
`for` über einen Wertebereich iteriert. Ihr habt die Datei
`vorlage.py` aus diesem Ordner.

## Pflichtteil

1. Legt eine Liste `namen` mit mindestens vier Namen (Strings) an.
2. Gebt das erste und das letzte Element der Liste aus (Tipp: Index
   `0` bzw. `-1`).
3. Gebt mit einer `for`-Schleife jeden Namen einzeln aus.
4. Gebt die Länge der Liste mit `len()` aus.
5. Fügt der Liste mit `append()` einen weiteren Namen hinzu und gebt
   die komplette Liste erneut aus.
6. Legt eine Liste `zahlen` mit mindestens fünf Zahlen an und berechnet
   mit einer `for`-Schleife die Summe aller Zahlen (ohne die eingebaute
   Funktion `sum()` zu benutzen).

## Erwartete Ausgabe (Beispiel)

```
Erster Name: Anna
Letzter Name: Tom
Anna
Ben
Clara
Tom
Anzahl Namen: 4
['Anna', 'Ben', 'Clara', 'Tom', 'Lea']
Summe der Zahlen: 37
```

(Eure Werte hängen von den gewählten Namen/Zahlen ab.)

## Erweiterung

Sucht in `zahlen` mit einer `for`-Schleife die größte Zahl, ohne die
eingebaute Funktion `max()` zu benutzen, und gebt sie aus.
