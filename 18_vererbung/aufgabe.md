# Block 18 – Vererbung

## Ziel

Ihr lernt Vererbung (*Inheritance*): Eine Klasse kann Eigenschaften und
Methoden einer anderen Klasse übernehmen und dabei einzelne Methoden
überschreiben oder neue hinzufügen – der natürliche nächste Schritt
nach der Klassen-Serie (Block 17, 17b–17e).

## Ausgangslage

Ihr habt die gesamte Klassen-Serie (Block 17–17e) abgeschlossen. Ihr
habt die Datei `vorlage.py` aus diesem Ordner.

## Hintergrund

### 1. Eine Basisklasse (Elternklasse)

```python
class Tier:
    def __init__(self, name, gewicht):
        self.name = name
        self.gewicht = gewicht

    def fuettern(self):
        self.gewicht += 1

    def laut(self):
        return "..."
```

### 2. Eine Unterklasse (Kindklasse) erbt davon

```python
class Schwein(Tier):
    def laut(self):
        return "Oink!"
```

`Schwein(Tier)` bedeutet: "Schwein erbt alles von Tier". Ohne eigene
`__init__` nutzt `Schwein` automatisch die von `Tier` – `name`,
`gewicht` und `fuettern()` funktionieren also sofort, ohne dass ihr sie
in `Schwein` neu schreiben müsst. Die Methode `laut()` wird dagegen
**überschrieben** (*Override*): Ruft ihr sie für ein `Schwein`-Objekt
auf, läuft die Version aus `Schwein`, nicht die aus `Tier`.

### 3. super() – die Elternklasse trotzdem mitbenutzen

Wollt ihr in der Kindklasse eine eigene `__init__` schreiben, aber
trotzdem den Code der Elternklasse wiederverwenden (statt ihn zu
duplizieren), ruft ihr sie mit `super()` auf:

```python
class Schwein(Tier):
    def __init__(self, name, gewicht, rasse):
        super().__init__(name, gewicht)   # ruft Tier.__init__ auf
        self.rasse = rasse

    def laut(self):
        return "Oink!"
```

### 4. isinstance() und die Klassenhierarchie

```python
schwein1 = Schwein("Bello", 50, "Hausschwein")
print(isinstance(schwein1, Schwein))   # True
print(isinstance(schwein1, Tier))      # True - Schwein IST AUCH EIN Tier
```

## Pflichtteil

1. Definiert die Basisklasse `Tier` mit `__init__(self, name,
   gewicht)`, `fuettern(self)` und `laut(self)` (gibt `"..."` zurück).
2. Definiert `Schwein(Tier)`, das `laut(self)` überschreibt und
   `"Oink!"` zurückgibt.
3. Definiert `Kuh(Tier)`, das `laut(self)` überschreibt und `"Muh!"`
   zurückgibt.
4. Erweitert `Schwein` um eine eigene `__init__(self, name, gewicht,
   rasse)`, die mit `super().__init__(name, gewicht)` die Elternklasse
   nutzt und zusätzlich `self.rasse = rasse` setzt.
5. Erstellt ein `Schwein`- und ein `Kuh`-Objekt. Gebt für beide `name`,
   `gewicht` und `laut()` aus.
6. Zeigt mit `isinstance()`: Das `Schwein`-Objekt ist eine Instanz von
   `Schwein` **und** von `Tier`, aber **nicht** von `Kuh`.

## Erwartete Ausgabe (Beispiel)

```
Bello 50 Oink!
Elsa 40 Muh!
True
True
False
```

## Erweiterung

Fügt in `Tier` eine Methode `info(self)` hinzu, die
`f"{self.name} ({self.gewicht} kg) sagt {self.laut()}"` zurückgibt.
Ruft `info()` sowohl für das `Schwein`- als auch für das `Kuh`-Objekt
auf. Obwohl `info()` nur **einmal**, in `Tier`, definiert ist, nutzt
sie bei jedem Objekt automatisch dessen **eigene** `laut()`-Version –
dieses Verhalten (dieselbe Methode verhält sich je nach tatsächlicher
Klasse des Objekts unterschiedlich) nennt man *Polymorphismus*.
