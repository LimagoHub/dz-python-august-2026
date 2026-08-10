# Block 5 – Schleifen (for/while)

## Ziel

Ihr lernt, wie man mit `for` und `while` Anweisungen wiederholt
ausführt.

## Ausgangslage

Ihr habt Block 4 (Kontrollstrukturen) abgeschlossen und wisst, wie man
mit `if`/`elif`/`else` verzweigt. Ihr habt die Datei `vorlage.py` aus
diesem Ordner.

## Pflichtteil

1. Gebt mit einer `for`-Schleife und `range()` die Zahlen von 1 bis 10
   aus (eine Zahl pro Zeile).
2. Berechnet mit einer `for`-Schleife die Summe aller Zahlen von 1 bis
   100 und gebt das Ergebnis aus.
3. Gebt mit einer `for`-Schleife und `range()` nur die geraden Zahlen
   von 2 bis 20 aus (Tipp: dritter `range()`-Parameter, die
   Schrittweite).
4. Schreibt eine `while`-Schleife, die eine Zahl `n` so lange
   halbiert (Ganzzahldivision `//`), bis sie `0` erreicht, und gibt bei
   jedem Schritt den Zwischenwert aus.

## Erwartete Ausgabe (Beispiel, Auszug)

```
1
2
...
10
Summe 1 bis 100: 5050
2
4
...
20
100
50
25
12
6
3
1
0
```

## Erweiterung

Erweitert Aufgabe 4 so, dass `n` per `input()` abgefragt wird. Zählt
zusätzlich mit einer Variable `schritte`, wie oft halbiert wurde, bis
`0` erreicht ist, und gebt die Anzahl am Ende aus.
