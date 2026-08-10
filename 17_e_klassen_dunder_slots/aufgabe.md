# Block 17e – Klassen & Objekte (Teil 5: Dunder-Methoden und __slots__)

## Ziel

Ihr lernt die wichtigsten "Dunder"-Methoden kennen (Methoden mit
doppeltem Unterstrich vorn und hinten, z. B. `__init__`, `__del__`,
`__str__`), versteht, was die doppelten Unterstriche bedeuten und dass
ihr solche Methoden selbst definieren könnt. Außerdem lernt ihr mit
`__slots__`, wie man verhindert, dass ein Objekt nachträglich beliebig
neue Eigenschaften bekommt.

## Ausgangslage

Ihr habt Block 17 (Klassen Teil 1) und Block 17b (Getter/Setter,
`_attribut`-Konvention) abgeschlossen. Ihr habt die Datei `vorlage.py`
aus diesem Ordner.

## Hintergrund

### 1. Was bedeuten die doppelten Unterstriche?

Ihr kennt aus Block 17b bereits den **einfachen** Unterstrich
(`_gewicht`) als Konvention für "privat, bitte nicht direkt anfassen".
Doppelte Unterstriche haben eine **andere** Bedeutung, und zwar je
nachdem, ob sie nur vorne oder vorne **und** hinten stehen:

- **Vorne und hinten** (`__init__`, `__del__`, `__str__`, ...): Das
  sind **"Dunder"-Methoden** (von *double underscore*), auch *Magic
  Methods* genannt. Diese Namen sind von Python für ein festes
  Protokoll reserviert – Python ruft sie an bestimmten, klar
  definierten Stellen **automatisch** auf (z. B. `__init__` beim
  Erzeugen eines Objekts). Sie sind **nicht** privat, sondern im
  Gegenteil der offizielle Weg, wie eure Klasse mit eingebauten
  Funktionen (`print()`, `len()`, `==`, ...) zusammenspielt.
- **Nur vorne**, ohne doppelten Unterstrich hinten (z. B. `__gewicht`):
  Das löst *Name Mangling* aus – Python benennt das Attribut intern
  automatisch in `_Klassenname__gewicht` um, um Namenskollisionen bei
  Vererbung zu vermeiden. Das ist ein Sonderfall, den ihr in diesem
  Kurs nicht braucht; die gängige "privat"-Konvention bleibt der
  **einfache** Unterstrich aus Block 17b.

### 2. Ja, ihr könnt eigene Dunder-Methoden definieren!

Das ist sogar der übliche Weg, damit sich eure eigenen Klassen "wie
eingebaute Typen" verhalten. Ihr kennt bereits `__init__`
(Konstruktor). Hier eine Auswahl weiterer wichtiger Dunder-Methoden:

| Methode | Wird aufgerufen bei | Zweck |
|---|---|---|
| `__init__(self, ...)` | `Schwein(...)` | Objekt initialisieren (bekannt) |
| `__del__(self)` | Objekt wird zerstört | "Destruktor" – siehe Warnung unten |
| `__str__(self)` | `str(obj)`, `print(obj)` | lesbare Darstellung für Menschen |
| `__repr__(self)` | `repr(obj)`, Konsole, Fallback für `str()` | eindeutige, code-nahe Darstellung |
| `__eq__(self, other)` | `obj1 == obj2` | Gleichheit definieren (sonst nur Identität) |
| `__len__(self)` | `len(obj)` | macht `len()` auf eurem Objekt nutzbar |

```python
class Schwein:
    def __init__(self, name="Nobody", gewicht=10):
        self.name = name
        self.gewicht = gewicht

    def __str__(self):
        return f"Schwein {self.name} ({self.gewicht} kg)"
```

```python
schwein1 = Schwein("Bello", 50)
print(schwein1)   # ruft automatisch __str__ auf -> Schwein Bello (50 kg)
```

**Warnung zu `__del__`:** Anders als `__init__` läuft `__del__` nicht
zuverlässig zu einem vorhersagbaren Zeitpunkt (abhängig davon, wann
Pythons Garbage Collector das Objekt tatsächlich entfernt). Verlasst
euch für wichtiges Aufräumen (Dateien schließen, Verbindungen trennen)
lieber auf `with`/Context-Manager (Block 15) statt auf `__del__`.

### 3. __slots__: neue Attribute verhindern

Normalerweise könnt ihr einem Objekt jederzeit **beliebige neue**
Attribute geben, die in `__init__` gar nicht vorgesehen waren:

```python
schwein1.farbe = "rosa"   # funktioniert einfach so - auch unerwuenscht!
```

Mit `__slots__` legt ihr im Klassenkörper explizit fest, welche
Attributnamen überhaupt erlaubt sind. Ein Zugriff auf einen anderen
Namen löst einen `AttributeError` aus:

```python
class Schwein:
    __slots__ = ("name", "gewicht")

    def __init__(self, name="Nobody", gewicht=10):
        self.name = name
        self.gewicht = gewicht
```

```python
schwein1 = Schwein("Bello", 50)
schwein1.farbe = "rosa"   # AttributeError: 'Schwein' object has no attribute 'farbe'
```

## Pflichtteil

1. Nehmt die `Schwein`-Klasse aus Block 17 (`name`, `gewicht`,
   `fuettern()`) und fügt `__str__(self)` hinzu (siehe Beispiel oben).
   Testet mit `print(schwein1)`.
2. Fügt `__repr__(self)` hinzu, das eine code-nahe Darstellung liefert,
   z. B. `f"Schwein(name={self.name!r}, gewicht={self.gewicht!r})"`.
   Gebt `repr(schwein1)` aus und vergleicht die Ausgabe mit `str()`.
3. Fügt `__eq__(self, other)` hinzu: Zwei Schweine gelten als gleich,
   wenn `name` **und** `gewicht` übereinstimmen. Erstellt zwei Objekte
   mit denselben Werten und vergleicht sie mit `==` – ohne `__eq__`
   wäre das Ergebnis `False` gewesen (Python vergleicht sonst nur die
   Identität, siehe Block 9).
4. Fügt `__len__(self)` hinzu, das `self.gewicht` zurückgibt. Testet
   `len(schwein1)`.
5. Fügt `__del__(self)` hinzu, das eine Abschiedsmeldung ausgibt (z. B.
   `f"{self.name} wird entfernt"`). Erstellt ein temporäres Objekt und
   löscht es explizit mit `del`, um die Meldung zu beobachten.

## Erwartete Ausgabe (Beispiel)

```
Schwein Bello (50 kg)
Schwein(name='Bello', gewicht=50)
True
50
Nobody wird entfernt
```

Am Ende des Skripts werden zusätzlich alle übrigen Schwein-Objekte
(`schwein1`, `schwein_a`, `schwein_b`) beim Beenden des Programms
zerstört – ihr seht deshalb noch weitere `"... wird entfernt"`-Zeilen
danach. Genau das meint die Warnung oben: **wann** genau `__del__`
läuft, ist nicht exakt vorhersagbar – bei `temp` sofort durch das
explizite `del`, bei den anderen Objekten erst beim Programmende.

## Erweiterung

Baut eine zweite Version der Klasse mit `__slots__ = ("name",
"gewicht")` (ohne `__del__`, um die Ausgabe übersichtlich zu halten).
Erstellt ein Objekt und versucht testweise, ein neues Attribut zu
vergeben, z. B. `schwein1.farbe = "rosa"`. Fangt den `AttributeError`
mit `try`/`except` ab und gebt eine passende Meldung aus.
