# Block 18a – Abstrakte Klassen und Interfaces

## Ziel

Ihr lernt, wie man mit dem `abc`-Modul verhindert, dass eine
Basisklasse direkt instanziiert werden kann (*abstrakte Klasse*), und
wie man in Python das aus Java bekannte Konzept eines **Interface**
nachbildet – eine rein abstrakte Klasse ohne eigenen Zustand, die nur
vorschreibt, *welche* Methoden es geben muss, nicht *wie* sie
funktionieren.

## Ausgangslage

Ihr habt Block 18 (Vererbung: `Tier`, `Schwein`, `Kuh`) abgeschlossen.
Ihr habt die Datei `vorlage.py` aus diesem Ordner.

## Hintergrund

### 1. Das Problem: Tier() ergibt inhaltlich keinen Sinn

In Block 18 konntet ihr `Tier("X", 1)` erzeugen, obwohl "ein Tier ohne
festgelegte Art" nichts Sinnvolles ist – `Tier` sollte eigentlich nur
ein Bauplan für `Schwein`, `Kuh`, usw. sein.

### 2. Abstrakte Klassen mit abc

```python
from abc import ABC, abstractmethod

class Tier(ABC):
    def __init__(self, name, gewicht):
        self.name = name
        self.gewicht = gewicht

    def fuettern(self):
        self.gewicht += 1

    @abstractmethod
    def laut(self):
        pass
```

`Tier` erbt von `ABC` und markiert `laut()` mit `@abstractmethod` –
ohne Implementierung. `Tier("X", 1)` löst jetzt einen `TypeError` aus.
Jede Unterklasse **muss** `laut()` überschreiben, um selbst
instanziierbar zu sein.

### 3. Interfaces: rein abstrakte Klassen ohne Zustand

Java kennt mit `interface` ein eigenes Sprachkonstrukt: nur
Methodensignaturen, kein Zustand, keine Implementierung – und eine
Klasse darf mehrere Interfaces gleichzeitig implementieren, obwohl sie
nur von einer einzigen Klasse erben darf.

Python hat kein eigenes `interface`-Schlüsselwort, bildet dasselbe
Konzept aber mit ABCs nach, die **nur** abstrakte Methoden enthalten
(kein `__init__`, keine Attribute). Und weil Python – anders als Java
bei Klassen – generell **Mehrfachvererbung** erlaubt, kann eine Klasse
problemlos mehrere solcher "Interfaces" gleichzeitig implementieren:

```python
class Fuetterbar(ABC):
    @abstractmethod
    def fuettern(self):
        pass


class LautGebend(ABC):
    @abstractmethod
    def laut(self):
        pass


class Tier(Fuetterbar, LautGebend):
    def __init__(self, name, gewicht):
        self.name = name
        self.gewicht = gewicht

    def fuettern(self):
        self.gewicht += 1
    # laut() wird NICHT implementiert -> Tier bleibt abstrakt
```

`Tier` implementiert das Interface `Fuetterbar` bereits vollständig,
lässt `LautGebend` aber offen – erst eine konkrete Unterklasse wie
`Schwein` schließt die Lücke und wird dadurch instanziierbar.

### 4. isinstance() gegen ein Interface prüfen

```python
print(isinstance(schwein1, Fuetterbar))   # True
print(isinstance(schwein1, LautGebend))   # True
```

So lässt sich prüfen, ob ein Objekt eine bestimmte **Fähigkeit** hat –
unabhängig davon, wo es in der Klassenhierarchie steht.

## Pflichtteil

1. Definiert die Interfaces `Fuetterbar` (`abstractmethod
   fuettern(self)`) und `LautGebend` (`abstractmethod laut(self)`) als
   ABCs ohne `__init__` und ohne Attribute.
2. Definiert `Tier(Fuetterbar, LautGebend)` mit `__init__(self, name,
   gewicht)` und einer konkreten `fuettern(self)`. `laut(self)` bleibt
   **nicht** implementiert – `Tier` bleibt damit abstrakt.
3. Versucht testweise `Tier("X", 1)` direkt zu erzeugen, fangt den
   `TypeError` mit `try`/`except` ab und gebt eine Meldung aus.
4. Definiert `Schwein(Tier)` und `Kuh(Tier)` wie in Block 18, die
   `laut()` implementieren und damit konkret (instanziierbar) werden.
5. Erstellt ein `Schwein`-Objekt und prüft mit `isinstance()`, ob es
   sowohl `Fuetterbar` als auch `LautGebend` ist.

## Erwartete Ausgabe (Beispiel)

```
Ungültig: Can't instantiate abstract class Tier without an implementation for abstract method 'laut'
Bello 50 Oink!
True
True
```

(Der genaue Wortlaut der Fehlermeldung kann je nach Python-Version
leicht abweichen – wichtig ist, dass ein `TypeError` auftritt.)

## Erweiterung

Fügt ein drittes, unabhängiges Interface `Vergleichbar` hinzu mit
`abstractmethod ist_schwerer_als(self, andere)`. Lasst **nur**
`Schwein` dieses Interface zusätzlich implementieren (`Kuh` nicht).
Prüft anschließend mit `isinstance()` für ein `Schwein`- und ein
`Kuh`-Objekt, ob sie `Vergleichbar` sind – und beobachtet den
Unterschied.
