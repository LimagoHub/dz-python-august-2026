# Block 13 – Sets

## Ziel

Ihr lernt die Datenstruktur `set` (Menge) kennen: eindeutige,
ungeordnete Elemente sowie Mengenoperationen wie Vereinigung,
Schnittmenge und Differenz.

## Ausgangslage

Ihr habt Block 7 (Listen) und Block 12 (Tupel) abgeschlossen. Ihr habt
die Datei `vorlage.py` aus diesem Ordner.

## Hintergrund

### 1. Sets enthalten jedes Element nur einmal

Ein `set` wird mit geschweiften Klammern erzeugt und entfernt
automatisch Duplikate:

```python
zahlen = {1, 2, 2, 3, 3, 3}
print(zahlen)   # {1, 2, 3}
```

Praktisch, um aus einer Liste mit Duplikaten die eindeutigen Werte zu
gewinnen: `set(meine_liste)`.

> Achtung: `{}` allein erzeugt ein **leeres Dictionary**, kein leeres
> Set! Ein leeres Set schreibt man `set()`.

### 2. Sets sind ungeordnet

Ein Set hat keine feste Reihenfolge und keinen Index – `zahlen[0]`
funktioniert nicht. Man prüft stattdessen mit `in`, ob ein Element
enthalten ist, oder iteriert mit `for`.

### 3. Mengenoperationen

```python
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)   # Vereinigung: {1, 2, 3, 4, 5, 6}
print(a & b)   # Schnittmenge: {3, 4}
print(a - b)   # Differenz (in a, aber nicht in b): {1, 2}
print(a ^ b)   # Symmetrische Differenz (in genau einer Menge): {1, 2, 5, 6}
```

## Pflichtteil

1. Legt eine Liste `farben_liste = ["rot", "blau", "rot", "grün", "blau"]`
   an. Erzeugt daraus mit `set(...)` eine Menge `farben_set` und gebt
   sie aus – zeigt so, wie Duplikate verschwinden.
2. Prüft mit `in`, ob `"grün"` in `farben_set` enthalten ist, und gebt
   das Ergebnis aus.
3. Legt zwei Mengen `gruppe_a = {"Anna", "Ben", "Clara"}` und
   `gruppe_b = {"Clara", "David", "Anna"}` an.
   - Gebt die Vereinigung (`|`) aus: alle Personen, die in
     mindestens einer Gruppe sind.
   - Gebt die Schnittmenge (`&`) aus: Personen in beiden Gruppen.
   - Gebt die Differenz (`-`) aus: Personen nur in `gruppe_a`.
4. Fügt `gruppe_a` mit `add()` eine neue Person hinzu und gebt die
   Menge danach aus.

## Erwartete Ausgabe (Beispiel)

```
{'rot', 'blau', 'grün'}
'grün' enthalten: True
{'Anna', 'Ben', 'Clara', 'David'}
{'Anna', 'Clara'}
{'Ben'}
{'Anna', 'Ben', 'Clara', 'Emma'}
```

(Die Reihenfolge der Ausgabe eines Sets kann bei euch abweichen – Sets
sind ungeordnet!)

## Erweiterung

Schreibt eine Funktion `hat_duplikate(liste)`, die `True` zurückgibt,
wenn eine Liste doppelte Werte enthält, sonst `False`. Tipp: Vergleicht
die Länge der Liste mit der Länge von `set(liste)`.
