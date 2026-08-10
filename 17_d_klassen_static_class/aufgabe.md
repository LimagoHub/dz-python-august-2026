# Block 17d – Klassen & Objekte (Teil 4: @staticmethod und @classmethod)

## Ziel

Ihr lernt den Unterschied zwischen drei Methodenarten in einer Klasse:

- **Instanzmethode** (`self`) – braucht ein konkretes Objekt
- **Klassenmethode** (`@classmethod`, `cls`) – bezieht sich auf die
  Klasse als Ganzes, nicht auf ein einzelnes Objekt
- **Statische Methode** (`@staticmethod`) – braucht weder `self` noch
  `cls`, ist nur thematisch in der Klasse "geparkt"

Als durchgehendes Beispiel zählt ihr, wie viele `Schwein`-Objekte
insgesamt erzeugt wurden.

## Ausgangslage

Ihr habt Block 17 (Klassen Teil 1) und Block 9 (Scopes, insbesondere
Shadowing) abgeschlossen. Ihr habt die Datei `vorlage.py` aus diesem
Ordner.

## Hintergrund

### 1. Klassenattribute

Ein Attribut, das direkt im Klassenkörper (nicht in `__init__`) steht,
gehört zur **Klasse selbst** und wird von **allen** Instanzen geteilt:

```python
class Schwein:
    anzahl_schweine = 0   # Klassenattribut - gehoert der Klasse, nicht einem Objekt
```

### 2. Vorsicht, Falle: Klassenattribut im Konstruktor erhöhen

Um bei jedem neuen Objekt mitzuzählen, müsst ihr **über den
Klassennamen** zugreifen, nicht über `self`:

```python
    def __init__(self, name="Nobody", gewicht=10):
        self.name = name
        self.gewicht = gewicht
        Schwein.anzahl_schweine += 1   # richtig: ueber die Klasse
```

Schreibt ihr stattdessen `self.anzahl_schweine += 1`, passiert genau
das, was ihr aus Block 9 (Shadowing) und Block 11a kennt: Python liest
zwar noch den Wert der Klassenvariable (über `self` erreichbar, solange
keine gleichnamige Instanzvariable existiert), die **Zuweisung**
erzeugt aber eine neue **Instanzvariable**, die das Klassenattribut nur
für dieses eine Objekt verdeckt. Jedes Schwein hätte danach sein
eigenes `anzahl_schweine = 1`, statt eines gemeinsamen Zählers – die
Erweiterung zu diesem Block zeigt das konkret.

### 3. Klassenmethoden mit @classmethod

Eine Klassenmethode bekommt statt `self` den Parameter `cls` (die
Klasse selbst) und eignet sich damit perfekt, um auf Klassenattribute
zuzugreifen – unabhängig von einer bestimmten Instanz:

```python
    @classmethod
    def anzahl(cls):
        return cls.anzahl_schweine
```

Aufrufbar sowohl über die Klasse als auch über eine Instanz:

```python
print(Schwein.anzahl())      # ueber die Klasse
print(schwein1.anzahl())     # ueber eine Instanz - gleiches Ergebnis!
```

### 4. Statische Methoden mit @staticmethod

Eine statische Methode braucht **weder** `self` **noch** `cls` – sie
ist einfach eine Hilfsfunktion, die inhaltlich zur Klasse gehört:

```python
    @staticmethod
    def ist_realistisches_gewicht(gewicht):
        return 1 <= gewicht <= 500
```

Auch sie lässt sich über die Klasse oder über eine Instanz aufrufen:

```python
print(Schwein.ist_realistisches_gewicht(300))   # True
print(schwein1.ist_realistisches_gewicht(9000))  # False
```

## Pflichtteil

1. Definiert `Schwein` mit Klassenattribut `anzahl_schweine = 0` und
   `__init__(self, name="Nobody", gewicht=10)`, das
   `Schwein.anzahl_schweine` bei jedem neuen Objekt korrekt erhöht
   (über den Klassennamen!). Ergänzt `fuettern(self)` wie gewohnt.
2. Fügt die Klassenmethode `anzahl(cls)` hinzu, die
   `cls.anzahl_schweine` zurückgibt.
3. Fügt die statische Methode `ist_realistisches_gewicht(gewicht)`
   hinzu (gültig, wenn `1 <= gewicht <= 500`).
4. Erstellt drei `Schwein`-Objekte und gebt danach `Schwein.anzahl()`
   aus (über die Klasse aufgerufen).
5. Ruft `anzahl()` zusätzlich über eine der Instanzen auf (z. B.
   `schwein1.anzahl()`) und zeigt, dass das Ergebnis identisch ist.
6. Testet `ist_realistisches_gewicht()` mit mindestens zwei Werten
   (einem gültigen, einem ungültigen) – einmal über die Klasse, einmal
   über eine Instanz aufgerufen.

## Erwartete Ausgabe (Beispiel)

```
3
3
True
False
```

## Erweiterung

Baut eine zweite, **fehlerhafte** Klasse `SchweinFalsch`, die im
Konstruktor `self.anzahl_schweine += 1` statt
`SchweinFalsch.anzahl_schweine += 1` verwendet. Erzeugt drei Objekte
davon und gebt für **jedes einzelne** Objekt `objekt.anzahl_schweine`
aus. Beobachtet, dass jedes Objekt `1` zeigt statt eines gemeinsam
hochgezählten Werts, und erklärt in einem Kommentar, warum (Shadowing –
siehe Hintergrund Punkt 2).
