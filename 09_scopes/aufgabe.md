# Block 9 – Scopes, Verdecken von Variablen, global und nonlocal

## Ziel

Ihr versteht, dass jede Funktion ihren eigenen "Namensraum" (Scope)
hat, wie Variablen gleichen Namens sich gegenseitig **verdecken**
können (Shadowing) und wie ihr mit `global` und `nonlocal` gezielt auf
Variablen außerhalb der aktuellen Funktion zugreift.

## Ausgangslage

Ihr habt Block 8 (Funktionen) abgeschlossen und wisst, wie man
Funktionen mit `def`, Parametern und `return` schreibt. Ihr habt die
Datei `vorlage.py` aus diesem Ordner.

## Hintergrund

### 1. Lokaler Scope

Variablen, die **innerhalb** einer Funktion angelegt werden, existieren
nur dort. Man nennt das den *lokalen Scope* der Funktion. Außerhalb der
Funktion sind sie unbekannt:

```python
def zeige():
    lokal = "Ich bin lokal"
    print(lokal)

zeige()          # Ausgabe: Ich bin lokal
print(lokal)      # NameError: name 'lokal' is not defined
```

### 2. Globale Variablen lesen

Eine Funktion darf eine Variable, die **außerhalb** aller Funktionen
angelegt wurde (*globaler Scope*), lesend verwenden, solange sie
innerhalb der Funktion nicht selbst neu zugewiesen wird:

```python
zahl = 10

def zeige_zahl():
    print(zahl)   # liest die globale Variable, kein Problem

zeige_zahl()      # Ausgabe: 10
```

### 3. Verdecken (Shadowing)

Sobald ihr einer Variablen **innerhalb** einer Funktion einen Wert
**zuweist**, erzeugt Python automatisch eine neue *lokale* Variable
mit diesem Namen – auch wenn draußen schon eine globale Variable
gleichen Namens existiert. Die lokale Variable *verdeckt* die globale
für die Dauer des Funktionsaufrufs; die globale Variable bleibt
unangetastet:

```python
zahl = 10

def veraendere():
    zahl = 99          # neue LOKALE Variable "zahl" - verdeckt die globale
    print("innen:", zahl)

veraendere()            # innen: 99
print("außen:", zahl)   # außen: 10  (die globale Variable ist unveraendert!)
```

Das ist eine häufige Fehlerquelle: Der Name ist gleich, aber es sind
**zwei komplett unabhängige Variablen**.

Besonders tückisch wird es, wenn ihr versucht, die Variable *mit sich
selbst* zu berechnen, z. B. `zahl = zahl + 1`. Das löst einen
`UnboundLocalError` aus – weil Python durch die Zuweisung `zahl = ...`
`zahl` im gesamten Funktionsrumpf als lokal behandelt, sie aber beim
Lesen (für `+ 1`) an dieser Stelle noch gar keinen Wert hat. Genau
dieses Problem löst `global` (siehe nächster Abschnitt).

### 4. `global` – bewusst die globale Variable verändern

Wollt ihr innerhalb einer Funktion wirklich die globale Variable
verändern (statt eine neue lokale zu erzeugen), müsst ihr das mit dem
Schlüsselwort `global` ankündigen:

```python
zahl = 10

def veraendere_global():
    global zahl     # ab jetzt ist "zahl" hier die globale Variable
    zahl = 99

veraendere_global()
print(zahl)          # 99 - die globale Variable wurde tatsächlich veraendert
```

### 5. Verschachtelte Funktionen und `nonlocal`

Definiert ihr eine Funktion **innerhalb** einer anderen Funktion, kann
die innere Funktion Variablen der äußeren Funktion lesend verwenden
(das nennt man den *umschließenden Scope*, engl. *enclosing scope*).
Wollt ihr eine solche Variable aber **verändern**, reicht `global`
nicht (die Variable ist ja nicht global, sondern lokal zur äußeren
Funktion) – dafür gibt es `nonlocal`:

```python
def erstelle_zaehler():
    stand = 0

    def zaehle():
        nonlocal stand   # meint "stand" aus erstelle_zaehler(), nicht global
        stand += 1
        return stand

    return zaehle

zaehler = erstelle_zaehler()
print(zaehler())   # 1
print(zaehler())   # 2
print(zaehler())   # 3
```

Ohne `nonlocal` würde `stand += 1` in `zaehle()` einen Fehler auslösen
(`UnboundLocalError`), weil Python durch die Zuweisung `stand += 1`
automatisch eine neue lokale Variable `stand` anlegen würde – die aber
beim Lesen (für die `+1`-Berechnung) noch gar keinen Wert hätte.

### Merkregel (LEGB)

Python sucht einen Namen in genau dieser Reihenfolge:

1. **L**ocal – im aktuellen Funktionsrumpf
2. **E**nclosing – in umschließenden Funktionen (bei Verschachtelung)
3. **G**lobal – auf Modulebene (außerhalb aller Funktionen)
4. **B**uilt-in – eingebaute Namen wie `print`, `len`, ...

## Pflichtteil

1. Schreibt eine Funktion `zeige_lokal()`, die eine lokale Variable
   anlegt und ausgibt. Versucht **testweise**, die Variable danach
   außerhalb der Funktion auszugeben, beobachtet den `NameError` in der
   Konsole und kommentiert die Zeile anschließend wieder aus, damit das
   Skript weiterläuft.
2. Legt eine globale Variable `punktestand = 0` an. Schreibt eine
   Funktion `punktestand_lokal_erhoehen()`, die *ohne* `global` eine
   lokale Variable `punktestand` auf `100` setzt und ausgibt. Ruft die
   Funktion auf und gebt davor und danach den globalen `punktestand`
   aus – zeigt so, dass er unverändert bleibt (Shadowing).
3. Schreibt eine Funktion `punktestand_global_erhoehen(punkte)`, die
   mit `global` die globale Variable `punktestand` tatsächlich um
   `punkte` erhöht. Ruft sie mehrfach auf und gebt `punktestand` danach
   aus.
4. Schreibt eine Funktion `erstelle_zaehler()`, die eine innere
   Funktion `zaehle()` zurückgibt. `zaehle()` soll bei jedem Aufruf
   eine umschließende Variable `stand` mit `nonlocal` um `1` erhöhen
   und den neuen Stand zurückgeben (wie im Beispiel oben). Erzeugt
   einen Zähler und ruft ihn dreimal auf.

## Erwartete Ausgabe (Beispiel)

```
Ich bin lokal
Vorher (global, unveraendert durch Shadowing): 0
innen (lokal): 100
Nachher (global, unveraendert durch Shadowing): 0
Nach global_erhoehen(5): 5
Nach global_erhoehen(3): 8
1
2
3
```

## Erweiterung

Erzeugt mit `erstelle_zaehler()` **zwei unabhängige** Zähler
(`zaehler_a` und `zaehler_b`) und ruft sie abwechselnd auf. Beobachtet,
dass jeder Zähler seinen **eigenen** `stand` mitbringt – obwohl beide
aus derselben Funktion `erstelle_zaehler()` erzeugt wurden und es keine
gemeinsame globale Variable gibt.
