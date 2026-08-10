# Block 17 – Klassen & Objekte (Teil 1: eine einfache Klasse)

## Ziel

Ihr lernt die Grundlagen von Klassen und Objekten kennen: Eine Klasse
beschreibt, welche **Eigenschaften** (Attribute) und welches
**Verhalten** (Methoden) ihre Objekte haben. Dieser Block ist der
erste von mehreren Schritten – wir starten bewusst ganz einfach.

## Ausgangslage

Ihr habt Block 8 (Funktionen) abgeschlossen und wisst, wie man
Funktionen mit `def` und Parametern schreibt. Ihr habt die Datei
`vorlage.py` aus diesem Ordner.

## Hintergrund

### 1. Eine Klasse definieren

```python
class Schwein:
    def __init__(self, name, gewicht):
        self.name = name
        self.gewicht = gewicht
```

- `class Schwein:` legt eine neue Klasse namens `Schwein` an.
- `__init__` ist eine spezielle Methode, der **Konstruktor** – sie
  läuft automatisch, wenn ein neues Objekt erzeugt wird, und legt die
  Startwerte fest.
- `self` bezeichnet immer "dieses eine Objekt" – über `self.name`
  bzw. `self.gewicht` merkt sich jedes Schwein seine eigenen Werte.
- Anders als bei einer Funktion mit Standardwerten gibt es hier
  **keine Vorbelegung** – `name` und `gewicht` müssen beim Erzeugen
  eines Objekts angegeben werden.

### 2. Ein Objekt erzeugen und benutzen

```python
schwein1 = Schwein("Bello", 50)
print(schwein1.name)      # Bello
print(schwein1.gewicht)   # 50
```

### 3. Eine Methode hinzufügen

Methoden sind Funktionen, die zur Klasse gehören und über `self` auf
die Attribute des jeweiligen Objekts zugreifen:

```python
class Schwein:
    def __init__(self, name, gewicht):
        self.name = name
        self.gewicht = gewicht

    def fuettern(self):
        self.gewicht += 1
```

Aufgerufen wird eine Methode über das Objekt:

```python
schwein1.fuettern()
print(schwein1.gewicht)   # 51
```

### 4. Jedes Objekt hat seine eigenen Attribute

Erzeugt ihr mehrere Schweine, hat jedes sein **eigenes** `name` und
`gewicht` – ganz ähnlich wie die unabhängigen Zähler aus Block 9
(Closures), nur diesmal über echte Objekte statt über `nonlocal`.

## Pflichtteil

1. Definiert die Klasse `Schwein` mit `__init__(self, name, gewicht)`
   wie im Beispiel oben.
2. Fügt die Methode `fuettern(self)` hinzu, die `self.gewicht` um `1`
   erhöht.
3. Erstellt zwei Schwein-Objekte mit unterschiedlichem Namen und
   Gewicht, z. B. `schwein1 = Schwein("Bello", 50)` und
   `schwein2 = Schwein("Emma", 42)`.
4. Gebt für beide Objekte `name` und `gewicht` aus, **bevor** ihr
   füttert.
5. Ruft `schwein1.fuettern()` dreimal auf, `schwein2.fuettern()` gar
   nicht.
6. Gebt `name` und `gewicht` für beide Objekte erneut aus – zeigt, dass
   nur `schwein1` schwerer geworden ist.

## Erwartete Ausgabe (Beispiel)

```
Bello 50
Emma 42
Bello 53
Emma 42
```

## Erweiterung

Fügt eine Methode `info(self)` hinzu, die einen Satz wie
`"Bello wiegt 53 kg"` als String **zurückgibt** (nicht direkt mit
`print()` ausgibt). Ruft sie für beide Schweine auf und gebt das
Ergebnis mit `print()` aus.
