# Block 12 – Tupel

## Ziel

Ihr lernt die Datenstruktur `tuple` kennen: Erzeugen, Unveränderlichkeit,
Unpacking und typische Einsatzzwecke wie mehrere Rückgabewerte einer
Funktion oder Schlüssel in einem Dictionary.

## Ausgangslage

Ihr habt Block 7 (Listen), Block 8 (Funktionen) und Block 11
(Dictionaries) abgeschlossen. Ihr habt die Datei `vorlage.py` aus
diesem Ordner.

## Hintergrund

### 1. Tupel erzeugen

Ein Tupel wird mit runden Klammern (oder auch nur mit Kommas)
geschrieben:

```python
punkt = (3, 7)
```

### 2. Unveränderlich (immutable)

Anders als Listen lassen sich Tupel nach dem Anlegen **nicht mehr
verändern**:

```python
punkt = (3, 7)
punkt[0] = 10   # TypeError: 'tuple' object does not support item assignment
```

### 3. Unpacking

Ihr könnt die Werte eines Tupels direkt mehreren Variablen zuweisen:

```python
punkt = (3, 7)
x, y = punkt
print(x, y)   # 3 7
```

### 4. Mehrere Rückgabewerte einer Funktion

Wenn eine Funktion mit `return a, b` mehrere Werte durch Komma getrennt
zurückgibt, verpackt Python sie automatisch in ein Tupel:

```python
def min_max(zahlen):
    return min(zahlen), max(zahlen)

kleinstes, groesstes = min_max([4, 12, 7, 9])
print(kleinstes, groesstes)   # 4 12
```

### 5. Variablen tauschen ohne Hilfsvariable

Weil `a, b = b, a` rechts zuerst ein Tupel `(b, a)` bildet und dieses
dann links auspackt, lassen sich zwei Variablen elegant vertauschen:

```python
a = 1
b = 2
a, b = b, a
print(a, b)   # 2 1
```

### 6. Tupel als Dictionary-Schlüssel

Listen können **nicht** als Dictionary-Schlüssel verwendet werden (sie
sind veränderlich), Tupel dagegen schon – praktisch z. B. für
Koordinaten:

```python
entfernungen = {(0, 0): 0, (3, 4): 5}
print(entfernungen[(3, 4)])   # 5
```

## Pflichtteil

1. Legt `punkt = (3, 7)` an, gebt das Tupel und `type(punkt)` aus.
2. Testet **testweise** `punkt[0] = 10`, beobachtet den `TypeError` in
   der Konsole und kommentiert die Zeile anschließend wieder aus.
3. Packt `punkt` per Unpacking in `x` und `y` aus und gebt beide aus.
4. Schreibt `min_max(zahlen)` wie im Beispiel oben. Ruft sie mit einer
   Liste eurer Wahl auf und packt das Ergebnis in zwei Variablen aus.
5. Vertauscht zwei Variablen `a = 1` und `b = 2` nur mit
   `a, b = b, a` und gebt beide danach aus.
6. Legt ein Dictionary `entfernungen` an, das Tupel-Koordinaten auf
   Zahlen abbildet (mindestens 3 Einträge), und gebt den Wert zu einer
   bestimmten Koordinate aus.

## Erwartete Ausgabe (Beispiel)

```
(3, 7)
<class 'tuple'>
3 7
4 12
2 1
5
```

## Erweiterung

Ein häufiger Stolperstein: `x = (5)` ist **kein** Tupel, sondern nur
eine Zahl in Klammern – für ein Ein-Element-Tupel braucht ihr ein
Komma: `y = (5,)`. Legt beide Variablen an und gebt jeweils `type(x)`
und `type(y)` aus, um den Unterschied zu sehen.
