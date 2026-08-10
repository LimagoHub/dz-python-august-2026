# Block 19 – Module

## Ziel

Ihr lernt, wie man eigenen Code auf mehrere Dateien aufteilt: Eine
`.py`-Datei ist bereits ein **Modul**, das andere Dateien mit `import`
einbinden können. Außerdem lernt ihr das `__name__ ==
"__main__"`-Idiom und werft einen kurzen Blick auf Module aus der
Standardbibliothek.

## Ausgangslage

Ihr habt Block 8 (Funktionen) abgeschlossen. In diesem Block arbeitet
ihr mit **zwei** Dateien: `vorlage.py` (euer Hauptprogramm) und
`mathe_helfer.py` (das Modul, das ihr selbst schreibt).

## Hintergrund

### 1. Ein Modul erzeugen und importieren

Jede `.py`-Datei ist automatisch ein Modul. Liegt `mathe_helfer.py` im
selben Ordner wie euer Hauptprogramm, reicht:

```python
import mathe_helfer

print(mathe_helfer.quadrat(5))   # Zugriff mit Praefix: modulname.funktion()
```

### 2. Gezielt importieren

```python
from mathe_helfer import durchschnitt

print(durchschnitt([1, 2, 3]))   # kein Praefix noetig
```

### 3. Mit Alias importieren

```python
import mathe_helfer as mh

print(mh.ist_gerade(4))
```

### 4. Das `__name__ == "__main__"`-Idiom

Jedes Modul hat eine eingebaute Variable `__name__`. Führt ihr die
Datei **direkt** aus, ist `__name__` gleich `"__main__"`. Wird die
Datei stattdessen **importiert**, ist `__name__` gleich ihrem
Modulnamen (z. B. `"mathe_helfer"`). Damit lässt sich Testcode in ein
Modul einbauen, der **nur** beim direkten Ausführen läuft, nicht aber,
wenn andere Dateien das Modul importieren:

```python
def quadrat(zahl):
    return zahl ** 2

if __name__ == "__main__":
    print("Testlauf von mathe_helfer.py:")
    print(quadrat(4))
```

### 5. Die Standardbibliothek

Python bringt viele fertige Module mit, die ihr genauso importiert,
z. B. `math` (mathematische Funktionen) oder `random`
(Zufallszahlen):

```python
import math
import random

print(math.sqrt(16))          # 4.0
print(random.randint(1, 6))   # zufaellige Zahl zwischen 1 und 6
```

## Pflichtteil

1. Erstellt die Datei `mathe_helfer.py` mit drei Funktionen:
   `quadrat(zahl)`, `ist_gerade(zahl)` und `durchschnitt(zahlen)`
   (kennt ihr sinngemäß schon aus früheren Blöcken).
2. Fügt in `mathe_helfer.py` einen `if __name__ == "__main__":`-Block
   hinzu, der die drei Funktionen testweise aufruft und die Ergebnisse
   ausgibt.
3. Führt `mathe_helfer.py` **direkt** aus – der Testblock läuft.
4. Importiert in `vorlage.py` das Modul mit `import mathe_helfer` und
   ruft `mathe_helfer.quadrat(6)` auf.
5. Importiert zusätzlich gezielt mit `from mathe_helfer import
   durchschnitt` und ruft die Funktion ohne Präfix auf.
6. Importiert das Modul zusätzlich mit Alias (`import mathe_helfer as
   mh`) und ruft `mh.ist_gerade(4)` auf.
7. Führt `vorlage.py` aus und beobachtet: Der Testblock aus
   `mathe_helfer.py` läuft **nicht** mit, obwohl das Modul importiert
   wird!

## Erwartete Ausgabe (Beispiel)

Beim direkten Ausführen von `mathe_helfer.py`:

```
Testlauf von mathe_helfer.py:
16
False
2.0
```

Beim Ausführen von `vorlage.py`:

```
36
2.0
True
```

## Erweiterung

Importiert die Standardbibliotheks-Module `math` und `random`. Gebt
`math.sqrt(16)` und `math.pi` aus. Simuliert außerdem dreimal einen
Würfelwurf mit `random.randint(1, 6)` und gebt jedes Ergebnis aus
(diese Werte sind bei jedem Lauf unterschiedlich – das ist normal).
