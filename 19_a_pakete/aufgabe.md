# Block 19a – Pakete

## Ziel

Ihr baut ein eigenes, **verschachteltes** Paket (mehrere Module in
mehreren Unterordnern) und lernt dabei `__init__.py`, relative Importe
und Re-Exports kennen – der nächste Schritt nach Block 19 (Module).

## Ausgangslage

Ihr habt Block 19 (Module) abgeschlossen. In diesem Block baut ihr die
Ordnerstruktur `tierwelt/` selbst nach (Anleitung unten) und schreibt
dann `vorlage.py` als Hauptprogramm, das daraus importiert.

## Hintergrund

### 1. Ein Paket ist ein Ordner mit __init__.py

```
tierwelt/
    __init__.py
    saeugetiere/
        __init__.py
        schwein.py
        kuh.py
    voegel/
        __init__.py
        huhn.py
```

Jeder Ordner mit `__init__.py` ist ein Paket bzw. Unterpaket – so lässt
sich beliebig **kaskadieren** (Pakete in Paketen).

### 2. Relative Importe innerhalb eines Pakets

Innerhalb eines Pakets importiert man mit einem führenden Punkt `.`
"aus dem gleichen Paket", statt den vollen Pfad erneut auszuschreiben:

```python
# in tierwelt/saeugetiere/__init__.py
from .schwein import Schwein   # "." = aus demselben Ordner (saeugetiere)
from .kuh import Kuh
```

### 3. __init__.py läuft beim ersten Import – und nur dann

```python
# tierwelt/saeugetiere/__init__.py
print("tierwelt.saeugetiere-Unterpaket wird geladen")

from .schwein import Schwein
from .kuh import Kuh
```

Diese `print()`-Zeile läuft automatisch, sobald irgendetwas aus
`tierwelt.saeugetiere` (oder einem seiner Module) zum **ersten Mal**
importiert wird – egal von wo. Importiert ihr danach noch einmal davon,
läuft sie **nicht** erneut (Python merkt sich bereits geladene Module).

### 4. Re-Export: kürzere Importpfade ermöglichen

Weil `saeugetiere/__init__.py` `Schwein` und `Kuh` re-exportiert,
könnt ihr sie **verkürzt** importieren:

```python
from tierwelt.saeugetiere import Kuh          # kurz, dank Re-Export
# statt:
from tierwelt.saeugetiere.kuh import Kuh      # voller Pfad, geht aber auch immer
```

`voegel/__init__.py` re-exportiert dagegen **nichts** – dort bleibt nur
der volle Pfad:

```python
from tierwelt.voegel.huhn import Huhn
```

## Pflichtteil

1. Baut die Ordnerstruktur `tierwelt/` mit den Unterpaketen
   `saeugetiere/` und `voegel/` wie oben gezeigt nach (jeweils mit
   `__init__.py`).
2. `schwein.py`: Klasse `Schwein` mit `__init__(self, name, gewicht)`
   und `laut(self)` (`"Oink!"`).
3. `kuh.py`: Klasse `Kuh` analog mit `laut(self)` → `"Muh!"`.
4. `huhn.py`: Klasse `Huhn` analog mit `laut(self)` → `"Gack!"`.
5. `saeugetiere/__init__.py`: re-exportiert `Schwein` und `Kuh` (siehe
   Beispiel oben), plus eine `print()`-Zeile, die das Laden meldet.
   `tierwelt/__init__.py` bekommt ebenfalls eine solche `print()`-Zeile.
   `voegel/__init__.py` bleibt leer.
6. In `vorlage.py`: importiert `Schwein` über den **vollen** Pfad
   (`from tierwelt.saeugetiere.schwein import Schwein`), `Kuh` über den
   **verkürzten** Weg (`from tierwelt.saeugetiere import Kuh`) und
   `Huhn` über den vollen Pfad (`from tierwelt.voegel.huhn import
   Huhn`).
7. Erstellt je ein Objekt und gebt `name` und `laut()` aus.
8. Beobachtet die Reihenfolge: Wann genau erscheinen die
   `print()`-Zeilen aus den `__init__.py`-Dateien relativ zu eurer
   eigenen Ausgabe?

## Erwartete Ausgabe (Beispiel)

```
tierwelt-Paket wird geladen
tierwelt.saeugetiere-Unterpaket wird geladen
Bello Oink!
Elsa Muh!
Henriette Gack!
```

Die beiden `print()`-Zeilen aus den `__init__.py`-Dateien erscheinen
**vor** eurer eigenen Ausgabe, weil sie schon beim allerersten `import`
laufen – lange bevor eure `print(schwein1.name, ...)`-Zeilen überhaupt
erreicht werden.

## Erweiterung

Fügt in `vorlage.py` **nach** eurer ersten Ausgabe einen zweiten,
erneuten `import tierwelt` (bzw. erneuten Import aus
`tierwelt.saeugetiere`) hinzu. Beobachtet: Die `print()`-Zeilen aus den
`__init__.py`-Dateien erscheinen **nicht** noch einmal – Python hat die
Pakete bereits geladen und merkt sich das für den Rest des
Programmlaufs (in `sys.modules`).
