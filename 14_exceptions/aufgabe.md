# Block 14 – Exceptions (try/except)

## Ziel

Ihr lernt, wie man mit `try`/`except` auf Laufzeitfehler reagiert,
statt das Programm abstürzen zu lassen – und wie man mit `raise` selbst
Fehler auslöst, um ungültige Zustände klar zu melden.

## Ausgangslage

Ihr habt in früheren Blöcken schon `int(input())` verwendet (z. B.
Block 6, Zahlenraten) – ohne Prüfung, ob wirklich eine Zahl eingegeben
wurde. Genau dieses Problem löst ihr jetzt. Ihr habt Block 8
(Funktionen) abgeschlossen und die Datei `vorlage.py` aus diesem
Ordner.

## Hintergrund

### 1. Das Grundgerüst: try/except

Ohne Behandlung bricht ein Fehler das ganze Programm ab:

```python
zahl = int("abc")   # ValueError: invalid literal for int() with base 10: 'abc'
```

Mit `try`/`except` fangt ihr den Fehler ab und könnt darauf reagieren:

```python
try:
    zahl = int("abc")
except ValueError:
    print("Das war keine gültige Zahl.")
```

### 2. Unterschiedliche Fehlertypen

Verschiedene Probleme lösen verschiedene *Exception-Typen* aus, z. B.
`ValueError` (falscher Wert), `ZeroDivisionError` (Division durch
0) oder `IndexError` (Index außerhalb der Liste). Ihr könnt gezielt nur
den erwarteten Typ abfangen:

```python
try:
    ergebnis = 10 / 0
except ZeroDivisionError:
    print("Division durch 0 ist nicht erlaubt.")
```

Mehrere Fehlertypen lassen sich in einem `except` mit Tupel oder in
mehreren `except`-Blöcken behandeln:

```python
try:
    zahl = int(werte[5])
except (ValueError, IndexError) as fehler:
    print("Problem:", fehler)
```

### 3. else und finally

`else` läuft nur, wenn **kein** Fehler aufgetreten ist; `finally`
läuft **immer** – egal ob Fehler oder nicht (z. B. zum Aufräumen):

```python
try:
    zahl = int("42")
except ValueError:
    print("Fehler beim Umwandeln")
else:
    print("Hat geklappt:", zahl)
finally:
    print("Das hier läuft immer.")
```

### 4. Eigene Fehler mit raise auslösen

Manchmal ist ein Wert zwar technisch gültig (z. B. eine Zahl), aber
inhaltlich unsinnig (z. B. ein negatives Alter). Mit `raise` könnt ihr
selbst einen Fehler auslösen:

```python
def pruefe_alter(alter):
    if alter < 0:
        raise ValueError("Alter darf nicht negativ sein")
    return alter
```

Der Aufrufer fängt das dann wie jeden anderen Fehler ab:

```python
try:
    pruefe_alter(-5)
except ValueError as fehler:
    print("Ungültig:", fehler)
```

## Pflichtteil

1. Schreibt eine Funktion `sichere_zahl_eingabe()`, die per `input()`
   nach einer Zahl fragt. Ist die Eingabe keine gültige Ganzzahl,
   fangt den `ValueError` ab, gebt eine Fehlermeldung aus und fragt in
   einer Schleife erneut, bis eine gültige Zahl eingegeben wurde. Gebt
   die gültige Zahl am Ende zurück.
2. Schreibt eine Funktion `teile(a, b)`, die `a / b` berechnet. Fangt
   `ZeroDivisionError` ab und gebt in dem Fall `None` zurück (mit einer
   Fehlermeldung über `print()`), sonst das Ergebnis.
3. Schreibt eine Funktion `hole_element(liste, index)`, die
   `liste[index]` zurückgibt. Fangt `IndexError` ab und gebt
   stattdessen `None` zurück (mit Fehlermeldung).
4. Schreibt eine Funktion `pruefe_alter(alter)` wie im Beispiel oben
   (löst `ValueError` bei negativem Alter aus). Ruft sie einmal mit
   einem gültigen und einmal mit einem negativen Wert auf und fangt
   den Fehler beim zweiten Aufruf mit `try`/`except` ab.

## Erwartete Ausgabe (Beispiel)

```
Das war keine gültige Zahl. Bitte erneut versuchen.
Gültige Zahl: 7
Division durch 0 ist nicht erlaubt.
Ergebnis: None
Index außerhalb der Liste.
Element: None
Alter ok: 23
Ungültig: Alter darf nicht negativ sein
```

## Erweiterung

Kombiniert `try`/`except`/`else`/`finally` in einer Funktion
`sichere_division(a, b)`, die `a / b` berechnet: Bei
`ZeroDivisionError` gebt eine Meldung aus, im `else`-Zweig das
Ergebnis, und im `finally`-Zweig immer `"Berechnung abgeschlossen"`.
