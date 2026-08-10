# Block 17c – Klassen & Objekte (Teil 3: Konstruktor "überladen")

## Ziel

Ihr lernt, wie man in Python das Fehlen echter Konstruktor-Überladung
(wie in Java: mehrere Konstruktoren mit unterschiedlicher
Parameteranzahl) mit **Standardwerten** ausgleicht – genau das Prinzip,
das ihr in Block 11a schon für normale Funktionen kennengelernt habt,
jetzt angewendet auf `__init__`.

## Ausgangslage

Ihr habt Block 17 (Klassen Teil 1: `Schwein` mit `__init__`,
`fuettern()`) und Block 11a (Parameter mit Standardwerten, "Überladen"
simulieren) abgeschlossen. Ihr habt die Datei `vorlage.py` aus diesem
Ordner.

## Hintergrund

### Das Problem

In Java könntet ihr für unterschiedliche Anwendungsfälle mehrere
Konstruktoren definieren:

```java
Schwein()                      // ohne Angaben
Schwein(String name)           // nur Name
Schwein(String name, int gewicht)  // Name und Gewicht
```

Python erlaubt aber nur **eine** `__init__`-Methode pro Klasse – eine
zweite `def __init__` würde die erste einfach überschreiben.

### Die Lösung: Standardwerte

```python
class Schwein:
    def __init__(self, name="Nobody", gewicht=10):
        self.name = name
        self.gewicht = gewicht

    def fuettern(self):
        self.gewicht += 1
```

Mit **einer einzigen** `__init__` lassen sich jetzt trotzdem alle drei
Fälle abdecken:

```python
schwein1 = Schwein()                # name="Nobody", gewicht=10 (beide Defaults)
schwein2 = Schwein("Bello")         # name="Bello", gewicht=10 (Default)
schwein3 = Schwein("Emma", 42)      # beide explizit angegeben
```

## Pflichtteil

1. Definiert die Klasse `Schwein` mit
   `__init__(self, name="Nobody", gewicht=10)` und der Methode
   `fuettern(self)` wie im Beispiel oben.
2. Erstellt drei Objekte gemäß der drei Aufrufvarianten:
   - komplett parameterlos,
   - nur mit Namen,
   - mit Namen und Gewicht.
3. Gebt für alle drei Objekte `name` und `gewicht` aus.
4. Füttert `schwein1` (das parameterlos erzeugte) zweimal und gebt sein
   Gewicht danach erneut aus – zeigt, dass die über Defaults gesetzten
   Werte ganz normal weiterverwendet werden können.

## Erwartete Ausgabe (Beispiel)

```
Nobody 10
Bello 10
Emma 42
Nobody 12
```

## Erweiterung

Ruft den Konstruktor noch einmal auf – diesmal **nur mit dem
Gewicht**, ohne den Namen anzugeben: `Schwein(gewicht=99)`. Das geht
nur mit einem **benannten Argument** (`gewicht=99`), weil `gewicht` bei
rein positionaler Angabe der zweite Parameter ist und ihr den ersten
(`name`) nicht überspringen könntet. Gebt `name` und `gewicht` dieses
Objekts aus und erklärt in einem Kommentar, warum
`Schwein(99)` hier **nicht** dasselbe Ergebnis liefern würde.
