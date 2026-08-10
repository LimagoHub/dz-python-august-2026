# Block 20 – Generatoren (yield)

## Ziel

Ihr lernt Generatorfunktionen mit `yield` kennen: Funktionen, die Werte
**einzeln, bei Bedarf** liefern, statt eine komplette Liste im Speicher
aufzubauen.

## Ausgangslage

Ihr habt Block 16 (List Comprehensions) und Block 14 (Exceptions)
abgeschlossen. Ihr habt die Datei `vorlage.py` aus diesem Ordner.

## Hintergrund

### 1. Das Problem: komplette Listen brauchen Speicher

Eine Funktion, die z. B. alle Quadratzahlen bis 10 Millionen als Liste
zurückgibt, muss diese komplette Liste im Speicher halten – selbst
wenn ihr am Ende nur die ersten drei Werte braucht.

### 2. yield statt return

```python
def quadratzahlen_bis(n):
    for zahl in range(1, n + 1):
        yield zahl ** 2
```

`yield` statt `return` macht aus einer Funktion einen **Generator**:
Der Aufruf `quadratzahlen_bis(5)` führt den Code **nicht sofort** aus,
sondern liefert ein Generator-Objekt zurück. Erst beim Iterieren läuft
der Code bis zum nächsten `yield`, **pausiert** dort und liefert den
Wert. Beim nächsten Schritt geht es genau an dieser Stelle weiter –
nicht von vorne.

```python
for quadrat in quadratzahlen_bis(5):
    print(quadrat)
```

### 3. Manuell mit next()

```python
gen = quadratzahlen_bis(3)
print(next(gen))   # 1
print(next(gen))   # 4
print(next(gen))   # 9
print(next(gen))   # StopIteration! Generator ist erschoepft.
```

Ist ein Generator erschöpft, löst `next()` eine `StopIteration`
-Exception aus – genau das, was eine `for`-Schleife im Hintergrund
automatisch abfängt (deshalb merkt ihr davon bei `for` nichts).

### 4. Generator Expressions

Genau wie List Comprehensions (Block 16), nur mit runden statt
eckigen Klammern – das Ergebnis ist aber ein **Generator**, keine
fertige Liste:

```python
quadrate_gen = (zahl ** 2 for zahl in range(1, 6))
print(sum(quadrate_gen))   # 55 - die Werte werden nur "on demand" berechnet
```

## Pflichtteil

1. Schreibt eine Generatorfunktion `gerade_zahlen_bis(n)`, die mit
   `yield` alle geraden Zahlen von 2 bis `n` liefert. Iteriert mit
   `for` darüber und gebt jede Zahl aus.
2. Erzeugt einen Generator `gen = gerade_zahlen_bis(6)` und ruft
   `next(gen)` **manuell** dreimal auf, gebt die Werte jeweils aus.
3. Ruft `next(gen)` ein viertes Mal auf und fangt die dabei
   auftretende `StopIteration` mit `try`/`except` ab (Block 14), gebt
   eine passende Meldung aus.
4. Schreibt eine Generator Expression, die die Quadrate der Zahlen 1
   bis 10 liefert, und berechnet mit `sum()` deren Summe.
5. Wandelt einen frischen `gerade_zahlen_bis(10)`-Generator mit
   `list(...)` in eine echte Liste um und gebt sie aus.

## Erwartete Ausgabe (Beispiel)

```
2
4
6
2
4
6
Generator ist erschöpft.
385
[2, 4, 6, 8, 10]
```

## Erweiterung

Schreibt einen **unendlichen** Generator `zaehler_ab(start)`, der mit
einer `while True`-Schleife und `yield` unendlich weiterzählt
(`start`, `start + 1`, `start + 2`, ...). **Achtung:** Iteriert
niemals mit einer normalen `for`-Schleife ohne `break` darüber – das
wäre eine Endlosschleife! Gebt stattdessen mit einer `for`-Schleife
und einem `if`/`break` nur die ersten fünf Werte aus.
