# Block 21 – Lambda-Funktionen

## Ziel

Ihr lernt anonyme Kurzfunktionen mit `lambda` kennen und wie sie
typischerweise zusammen mit `sorted()`, `map()` und `filter()`
eingesetzt werden.

## Ausgangslage

Ihr habt Block 8 (Funktionen) und Block 16 (List Comprehensions)
abgeschlossen. Ihr habt die Datei `vorlage.py` aus diesem Ordner.

## Hintergrund

### 1. lambda: eine Funktion ohne Namen, in einer Zeile

```python
quadrat = lambda x: x ** 2
print(quadrat(5))   # 25
```

Das entspricht:

```python
def quadrat(x):
    return x ** 2
```

`lambda` hat **kein** `def`, **keinen** Funktionsnamen und **kein**
`return` – der Ausdruck nach dem `:` wird automatisch zurückgegeben.
Meist wird `lambda` gar nicht erst einer Variable zugewiesen (dann
könnte man auch gleich `def` benutzen), sondern **direkt an Ort und
Stelle** übergeben, wo eine kleine Funktion gebraucht wird.

### 2. Typischer Einsatz: key bei sorted()

```python
personen = [("Anna", 23), ("Ben", 19), ("Clara", 31)]
nach_alter = sorted(personen, key=lambda person: person[1])
```

`key=lambda person: person[1]` sagt: "Sortiere nach dem zweiten
Element jedes Tupels (dem Alter)."

### 3. map(): eine Funktion auf jedes Element anwenden

```python
zahlen = [1, 2, 3, 4]
quadrate = list(map(lambda x: x ** 2, zahlen))
```

`map()` liefert (ähnlich wie ein Generator aus Block 20) die Ergebnisse
"on demand" – deshalb meist mit `list(...)` in eine echte Liste
umgewandelt.

### 4. filter(): nur Elemente behalten, für die die Funktion True liefert

```python
gerade = list(filter(lambda x: x % 2 == 0, zahlen))
```

### 5. Vergleich mit List Comprehensions

`map()`/`filter()` mit `lambda` und List Comprehensions (Block 16)
lösen oft dasselbe Problem – meist ist die Comprehension in Python
besser lesbar:

```python
quadrate = list(map(lambda x: x ** 2, zahlen))       # map + lambda
quadrate = [x ** 2 for x in zahlen]                   # Comprehension
```

Für `sorted(..., key=...)` gibt es dagegen **keine**
Comprehension-Alternative – dort ist `lambda` der Standardweg.

## Pflichtteil

1. Definiert `quadrat` als `lambda` (wie im Beispiel oben) und testet
   sie mit einem Wert.
2. Sortiert `personen = [("Anna", 23), ("Ben", 19), ("Clara", 31)]`
   mit `sorted(..., key=lambda ...)` nach dem Alter und gebt das
   Ergebnis aus.
3. Nutzt `map()` mit `lambda`, um aus `zahlen = [3, 8, 12, 5, 20]` die
   Quadrate zu berechnen (mit `list()` umwandeln), und gebt sie aus.
4. Nutzt `filter()` mit `lambda`, um aus `zahlen` nur die geraden
   Zahlen zu behalten, und gebt sie aus.
5. Löst Aufgabe 3 **zusätzlich** mit einer List Comprehension und
   zeigt mit `==`, dass beide Ergebnisse identisch sind.

## Erwartete Ausgabe (Beispiel)

```
25
[('Ben', 19), ('Anna', 23), ('Clara', 31)]
[9, 64, 144, 25, 400]
[8, 12, 20]
True
```

## Erweiterung

Sortiert eine Liste `woerter = ["Banane", "Kiwi", "Apfel", "Feige",
"Birne"]` zuerst nach **Länge**, bei gleicher Länge zusätzlich
**alphabetisch** – mit `key=lambda wort: (len(wort), wort)`. Ein Tupel
als Sortierschlüssel vergleicht Python automatisch Element für
Element, also erst nach Länge, bei Gleichstand nach dem zweiten
Tupelwert.
