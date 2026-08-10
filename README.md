# Python-Grundkurs – Kursbegleitendes Skript

Dieses Skript ist ein **Nachschlagewerk**: Es enthält nicht nur eine
Übersicht, sondern die tatsächlichen Erklärungen zu jedem Thema des
Kurses – mit Code-Beispielen, direkt zum Nachlesen, ohne dass ihr dafür
erst in die einzelnen Aufgabenordner wechseln müsst.

Das Lehrmaterial selbst ist in thematische **Blöcke** aufgeteilt, jeder
in einem eigenen Ordner `NN_thema/`, nach demselben Muster:

| Datei | Zweck |
|---|---|
| `aufgabe.md` | Aufgabenstellung: Ziel, Hintergrund/Theorie, Pflichtteil, erwartete Ausgabe, Erweiterung |
| `vorlage.py` | Rohfassung mit `# TODO`-Kommentaren für die Teilnehmer |
| `loesung.py` | fertige Lösung des Pflichtteils |
| `loesung_erweitert.py` | Lösung der Erweiterungsaufgabe |
| `demo/hinweis.md` | Platzhalter für den live vorgetippten Code aus der Erklärphase |

Manche Blöcke wurden **nachträglich zwischen bestehende Blöcke
eingeschoben**, weil sich im Kursverlauf noch ein Zwischenschritt als
sinnvoll herausgestellt hat. Sie tragen den Namenszusatz `_a`, `_b`,
... (z. B. `02_a_Variablen` zwischen `02_variablen` und
`03_operatoren`) – die Nummern der übrigen Blöcke wurden dabei bewusst
nicht verändert. Die Klassen-Einführung (`17_klassen` bis
`17_e_klassen_dunder_slots`) ist zusätzlich in fünf aufeinander
aufbauende Teile gestaffelt, weil OOP bewusst schrittweise eingeführt
wurde.

Zwei Ordner außerhalb dieses Schemas – `TTest/` und `T2Test/` – sind
lose Testprojekte und nicht Teil der eigentlichen Kursreihe.

---

## Vertiefung: `return zaehle` und die Sichtbarkeit von Funktionen

Diese Erläuterung stand am Anfang unserer Diskussionen zu diesem Kurs
und wird hier bewusst als Erstes ausführlich behandelt, weil sie eines
der Konzepte ist, das Einsteiger am meisten verwirrt: Funktionen sind
in Python ganz normale Objekte, die man wie jeden anderen Wert
zurückgeben und weiterreichen kann.

In [`09_scopes/loesung.py`](09_scopes/loesung.py) taucht dieser Code
auf:

```python
def erstelle_zaehler():
    stand = 0

    def zaehle():
        nonlocal stand
        stand += 1
        return stand

    return zaehle          # <-- diese Zeile


zaehler = erstelle_zaehler()
print(zaehler())            # 1
print(zaehler())            # 2
```

### Was macht `return zaehle` genau?

`return zaehle` gibt die Funktion `zaehle` **selbst** zurück – ohne
Aufruf-Klammern, also nicht das *Ergebnis* eines Aufrufs, sondern das
Funktionsobjekt als Wert. `erstelle_zaehler()` liefert damit "eine
aufrufbare Funktion" zurück, die man später beliebig oft ausführen
kann. Hätte dort `return zaehle()` gestanden (mit Klammern), wäre
sofort ein einziger Zahlenwert zurückgegeben worden – und danach gäbe
es keine Möglichkeit mehr, weiterzuzählen.

### Sichtbarkeit von `zaehle()`

- `zaehle` ist innerhalb von `erstelle_zaehler()` definiert – der Name
  `zaehle` existiert also nur im **lokalen Scope von
  `erstelle_zaehler()`**.
- Nach Ende des Aufrufs `erstelle_zaehler()` wird dieser lokale Scope
  normalerweise "aufgeräumt" – der Name `zaehle` ist von außen **nie**
  sichtbar oder aufrufbar. Ein Aufruf wie `zaehle()` auf oberster Ebene
  würde einen `NameError` auslösen.
- Was den Aufruf trotzdem ermöglicht: `return zaehle` gibt das
  **Funktionsobjekt** zurück, und `zaehler = erstelle_zaehler()`
  bindet es an einen **neuen** Namen. Von da an ruft man es als
  `zaehler()` auf – der ursprüngliche Name `zaehle` spielt keine Rolle
  mehr, nur das Objekt dahinter zählt.
- Das eigentlich Besondere ist die **Closure**: Obwohl
  `erstelle_zaehler()` längst fertig ist, bleibt die Variable `stand`
  am Leben, weil `zaehle` sie über `nonlocal` referenziert und `zaehle`
  selbst noch existiert (gehalten durch `zaehler`). Jeder Aufruf von
  `zaehler()` sieht daher denselben, weiterlaufenden `stand`. Ruft man
  `erstelle_zaehler()` ein zweites Mal auf, entsteht ein **eigener,
  unabhängiger** `stand`.

---

## Kursüberblick

![Kursüberblick über alle Blöcke](kursuebersicht.svg)

Die Grafik zeigt alle Blöcke in der tatsächlichen Unterrichtsreihenfolge,
farblich nach Themenbereich gruppiert. Blöcke mit der Markierung
"eingeschoben" wurden nachträglich zwischen bestehende Blöcke gesetzt.

---

## Die Blöcke im Detail

### [01_setup](01_setup/aufgabe.md) – PyCharm-Setup

Bevor irgendein Python-Konzept unterrichtet wird, muss die
Entwicklungsumgebung stehen. In PyCharm gehört zu jedem Projekt eine
eigene **virtuelle Umgebung** (venv) – ein isolierter Python-Interpreter
samt eigener installierter Pakete, damit sich verschiedene Projekte
nicht gegenseitig mit unterschiedlichen Paketversionen in die Quere
kommen. Ein Skript wird über den grünen *Run*-Pfeil oder Rechtsklick →
*Run* ausgeführt; die Ausgabe erscheint im Konsolenfenster darunter.
Das erste Skript ist bewusst simpel:

```python
import platform

print("Hallo, ich heisse Anna!")
print("Python-Version:", platform.python_version())
```

`platform.python_version()` liefert die installierte Python-Version als
String – nützlich, um zu bestätigen, dass die Umgebung korrekt
eingerichtet ist.

### [02_variablen](02_variablen/aufgabe.md) – Variablen & Datentypen

Python kennt (unter anderem) vier grundlegende Datentypen: `int`
(ganze Zahlen), `float` (Kommazahlen), `str` (Text) und `bool`
(Wahrheitswerte `True`/`False`). Eine Variable wird durch einfache
Zuweisung angelegt, ganz ohne Typdeklaration:

```python
name = "Anna"
alter = 23
groesse_m = 1.72
ist_student = True

print(f"Name: {name}")
print(type(name), type(alter), type(groesse_m), type(ist_student))
```

`f"..."` (ein **f-String**) erlaubt es, Variablen direkt mit
geschweiften Klammern `{}` in einen Text einzusetzen. `type(x)` verrät
den tatsächlichen Datentyp eines Werts. Wichtig: `input()` liefert
**immer** einen `str` zurück – für Zahlen muss das Ergebnis explizit
mit `int(...)` bzw. `float(...)` umgewandelt werden.

### [02_a_Variablen](02_a_Variablen/aufgabe.md) – Variablen als Name→Objekt-Bindung

In Python ist eine Variable **kein Behälter**, sondern ein **Name**,
der an ein **Objekt** gebunden ist. Das Objekt selbst besitzt einen
**Wert**, einen **Typ** (abfragbar mit `type(x)`) und eine **Identität**
(abfragbar mit `id(x)`, in CPython praktisch die Speicheradresse):

```python
x = 42
print(x, type(x), id(x))

y = x                # y zeigt jetzt auf DASSELBE Objekt wie x
print(x is y)        # True -> id(x) == id(y)

y = 99                # y bekommt jetzt ein NEUES Objekt
print(x is y)        # False -> x zeigt weiter auf 42, y auf 99
```

`is` vergleicht die **Identität** (dasselbe Objekt?), `==` vergleicht
den **Wert** (inhaltlich gleich?). Bei zwei unabhängig erzeugten, aber
inhaltlich gleichen Listen `a = [1, 2, 3]` und `b = [1, 2, 3]` gilt
`a == b` (gleicher Inhalt), aber `a is b` ist `False` (zwei
verschiedene Objekte im Speicher).

![Variable als Name, der auf ein Objekt zeigt](02_a_Variablen/variable_objekt.svg)

### [03_operatoren](03_operatoren/aufgabe.md) – Operatoren & Ausdrücke

Rechenoperatoren: `+` `-` `*` `/` (Division, liefert immer `float`),
`//` (Ganzzahldivision, rundet ab), `%` (Rest/Modulo), `**` (Potenz).
Vergleichsoperatoren `==` `!=` `<` `>` `<=` `>=` liefern jeweils einen
`bool`. Strings lassen sich mit `+` verketten oder eleganter mit
f-Strings zusammensetzen:

```python
a, b = 17, 5
print(a // b, a % b, a ** b)   # 3 2 1419857

vorname, nachname = "Anna", "Meier"
print(vorname + " " + nachname)
print(f"{vorname} {nachname}")
```

### [04_kontrollstrukturen](04_kontrollstrukturen/aufgabe.md) – if/elif/else

Mit `if`, `elif` und `else` verzweigt der Programmablauf abhängig von
Bedingungen. Python prüft die Bedingungen der Reihe nach von oben nach
unten und führt den **ersten** zutreffenden Zweig aus:

```python
if alter < 0:
    meldung = "Ungültiges Alter"
elif alter <= 17:
    meldung = "minderjährig"
elif alter <= 64:
    meldung = "volljährig"
else:
    meldung = "Rentenalter"
```

Wichtig: Einrückung ist in Python **syntaktisch bedeutsam** – sie
definiert, welche Zeilen zu welchem Block gehören (es gibt keine
`{}`-Klammern wie in Java/C).

### [05_schleifen](05_schleifen/aufgabe.md) – for/while

`for` iteriert über eine bekannte Anzahl von Werten, meist über
`range(start, stop, schritt)` (das `stop`-Ende ist dabei
ausgeschlossen):

```python
for zahl in range(2, 21, 2):   # 2, 4, 6, ..., 20 (Schrittweite 2)
    print(zahl)
```

`while` wiederholt, solange eine Bedingung `True` bleibt – passend,
wenn die Anzahl der Durchläufe vorher nicht feststeht:

```python
n = 100
while n != 0:
    n = n // 2
    print(n)
```

### [06_zahlenraten](06_zahlenraten/aufgabe.md) – Vom Struktogramm zum Code

Eine besondere Aufgabenform: Statt eines Codebeispiels bekommen die
Teilnehmer nur ein sprachneutrales **Struktogramm**
(Nassi-Shneiderman-Notation) und übersetzen es eigenständig 1:1 in
Python. Zentrales Konzept dabei: die **fußgesteuerte Schleife**
("wiederhole, bis ...", in anderen Sprachen `do-while`) – der
Schleifenrumpf läuft mindestens einmal, bevor die Abbruchbedingung
geprüft wird. Python kennt kein `do-while`, das Muster wird mit
`while True:` + `break` nachgebaut:

```python
zufallszahl = 623

while True:
    print("Bitte geben Sie eine Zahl zwischen 1 und 1000 ein.")
    versuch = int(input())

    if versuch < zufallszahl:
        print("Ihre Zahl ist zu klein")
    if versuch > zufallszahl:
        print("Ihre Zahl ist zu groß")
    if versuch == zufallszahl:
        break

print("Sie haben die Zahl geraten")
```

![Struktogramm Zahlenraten](06_zahlenraten/struktogramm.svg)

> **Zur Entstehung:** Die Vorlage für dieses Struktogramm war
> ursprünglich ein Java-Programm (in `Zahlenraten.java` im Ordner
> erhalten, aber bewusst nicht Teil der Teilnehmer-Unterlagen). Das
> Original enthielt einen Copy-Paste-Fehler – die Meldung für "zu groß"
> war fälschlich als "zu klein" dupliziert. Dieser Fehler wurde beim
> Übertragen ins Struktogramm stillschweigend korrigiert. Grundsatz für
> diesen Kurs: Fremdsprachiger Quellcode dient nur als **Vorlage für
> die Kursentwicklung**, niemals als Teilnehmermaterial.

### [07_listen](07_listen/aufgabe.md) – Listen

Eine `list` speichert eine geordnete, veränderliche Folge von Werten
(eckige Klammern). Zugriff über Index, auch **negativ** (`-1` = letztes
Element); `len()` liefert die Anzahl der Elemente, `append()` fügt ein
neues Element am Ende hinzu:

```python
namen = ["Anna", "Ben", "Clara", "Tom"]
print(namen[0], namen[-1])   # Anna Tom

for name in namen:
    print(name)

namen.append("Lea")
print(len(namen), namen)
```

### [08_funktionen](08_funktionen/aufgabe.md) – Funktionen

`def` kapselt Code in eine wiederverwendbare Funktion, `return` gibt
ein Ergebnis zurück. Parameter können Standardwerte haben:

```python
def begruessung(name, hoeflich=True):
    if hoeflich:
        return f"Guten Tag, {name}!"
    return f"Hi {name}!"
```

Nicht jede Funktion muss etwas zurückgeben – manche sollen nur etwas
*tun* (z. B. ausgeben). Fehlt `return`, liefert Python automatisch
`None`:

```python
def zeige_zahlen(zahlen):
    for zahl in zahlen:
        print(zahl)

print(zeige_zahlen([1, 2, 3]))   # gibt 1, 2, 3 aus, dann: None
```

`pass` ist eine Anweisung, die **nichts** tut – ein Platzhalter, wenn
Python syntaktisch einen Block erwartet (z. B. einen Funktionsrumpf),
für den es noch keinen Code gibt:

```python
def spaeter_fertig():
    pass   # noch nicht implementiert, aber syntaktisch gültig
```

### [09_scopes](09_scopes/aufgabe.md) – Scopes, Shadowing, global, nonlocal

Jede Funktion hat ihren eigenen **lokalen Scope**: Variablen, die
innerhalb angelegt werden, existieren nur dort.

```python
def zeige():
    lokal = "Ich bin lokal"
    print(lokal)

zeige()
print(lokal)   # NameError: name 'lokal' is not defined
```

Eine Funktion darf eine **globale** Variable lesend verwenden, solange
sie ihr innerhalb nicht selbst einen Wert zuweist. Sobald eine
Zuweisung stattfindet, erzeugt Python automatisch eine **neue lokale**
Variable mit demselben Namen – sie **verdeckt** (*Shadowing*) die
globale, für die Dauer des Funktionsaufrufs, ohne sie zu verändern:

```python
zahl = 10

def veraendere():
    zahl = 99                # neue LOKALE Variable, verdeckt die globale
    print("innen:", zahl)

veraendere()                  # innen: 99
print("außen:", zahl)         # außen: 10 (globale Variable unveraendert!)
```

Besonders tückisch: `zahl = zahl + 1` innerhalb der Funktion löst einen
`UnboundLocalError` aus – Python behandelt `zahl` durch die Zuweisung
im **gesamten** Funktionsrumpf als lokal, hat beim Lesen (für `+ 1`)
aber noch keinen Wert dafür.

Um eine globale Variable **wirklich** zu verändern, braucht es
`global`:

```python
zahl = 10

def veraendere_global():
    global zahl
    zahl = 99

veraendere_global()
print(zahl)   # 99
```

Bei **verschachtelten** Funktionen greift eine innere Funktion lesend
auf Variablen der äußeren zu (*enclosing scope*); zum Verändern braucht
es `nonlocal` statt `global`:

```python
def erstelle_zaehler():
    stand = 0

    def zaehle():
        nonlocal stand
        stand += 1
        return stand

    return zaehle
```

**Merkregel LEGB** – Python sucht einen Namen in dieser Reihenfolge:
**L**ocal → **E**nclosing → **G**lobal → **B**uilt-in.

### [10_strings](10_strings/aufgabe.md) – Strings vertiefen

Wichtige String-Methoden: `upper()`/`lower()` (Groß-/Kleinschreibung),
`split()` (in eine Liste von Wörtern zerlegen), `"-".join(liste)`
(umgekehrt: Liste zu String zusammenfügen), `strip()` (Leerzeichen am
Rand entfernen). Der `in`-Operator prüft, ob ein Teilstring vorkommt.
**Slicing** greift auf Teilbereiche eines Strings zu:
`text[start:stop]`, mit negativen Indizes vom Ende her, und mit
`text[::-1]` sogar rückwärts:

```python
text = "Python macht richtig viel Spaß"

print(text.upper())
print(text.split())          # ['Python', 'macht', ...]
print(text[0:6])              # Python
print(text[-5:])              # " Spaß"
print(text[::-1])             # rueckwaerts
```

### [11_dictionaries](11_dictionaries/aufgabe.md) – Dictionaries

Ein `dict` speichert Schlüssel-Wert-Paare. Zugriff über `[]` (löst
`KeyError` bei fehlendem Schlüssel aus) oder sicherer über
`.get(schluessel, standard)` (liefert einen Standardwert statt eines
Fehlers). Iteration über alle Paare mit `.items()`:

```python
person = {"name": "Anna", "alter": 23, "stadt": "Hamburg"}

print(person["name"])
print(person.get("beruf", "unbekannt"))   # kein KeyError

person["beruf"] = "Entwicklerin"          # neuen Schluessel hinzufuegen

for schluessel, wert in person.items():
    print(f"{schluessel}: {wert}")

print("stadt" in person)                  # True
```

### [11_a_parameter_mutable](11_a_parameter_mutable/aufgabe.md) – Container als Funktionsparameter

Wird eine Funktion aufgerufen, wird der Parametername an **dasselbe
Objekt** gebunden wie das übergebene Argument (kein Kopieren). Was
danach passiert, hängt vom Objekttyp ab:

**Immutable** (`int`, `float`, `str`, `bool`, `tuple`) – eine
Zuweisung im Funktionsrumpf erzeugt nur eine neue **lokale** Bindung,
das Original bleibt unberührt (dieselbe Shadowing-Mechanik wie in
Block 9):

```python
def verdopple_versuch(zahl):
    zahl = zahl * 2
    print("innen:", zahl)

n = 5
verdopple_versuch(n)
print("außen:", n)   # immer noch 5!
```

**Mutable** (`list`, `dict`, `set`) – **Verändern** (`append()`,
`liste[i] = ...`) wirkt nach außen, weil Parameter und Argument auf
dasselbe Objekt zeigen:

```python
def fuege_hinzu(liste, element):
    liste.append(element)

einkaufsliste = ["Milch"]
fuege_hinzu(einkaufsliste, "Brot")
print(einkaufsliste)   # ['Milch', 'Brot'] - Aenderung sichtbar!
```

Aber Vorsicht: Auch bei mutable Objekten wirkt eine **Neuzuweisung**
(`liste = [...]`) nie nach außen – Verändern und Neuzuweisen sind zwei
verschiedene Dinge.

**"Überladen" simulieren:** Python erlaubt keine echte
Funktionsüberladung (mehrere `def`s gleichen Namens). Ein Dictionary
als einzelner Parameter mit `.get(..., standard)` erreicht denselben
Effekt:

```python
def erstelle_auto(daten):
    marke = daten.get("marke", "unbekannt")
    farbe = daten.get("farbe", "weiß")
    ps = daten.get("ps", 100)
    print(f"{marke} in {farbe} mit {ps} PS")

erstelle_auto({"marke": "VW"})
erstelle_auto({"marke": "Audi", "farbe": "rot", "ps": 200})
```

Alternativ mit `**kwargs`, das benannte Argumente automatisch in einem
Dictionary sammelt: `def erstelle_auto(**daten): ...`, aufgerufen als
`erstelle_auto(marke="VW")`.

### [12_tupel](12_tupel/aufgabe.md) – Tupel

Ein `tuple` wird mit runden Klammern erzeugt und ist **unveränderlich**:

```python
punkt = (3, 7)
punkt[0] = 10   # TypeError: 'tuple' object does not support item assignment
```

**Unpacking** weist die Werte direkt mehreren Variablen zu:
`x, y = punkt`. Gibt eine Funktion mehrere, durch Komma getrennte
Werte zurück (`return a, b`), verpackt Python sie automatisch in ein
Tupel:

```python
def min_max(zahlen):
    return min(zahlen), max(zahlen)

kleinstes, groesstes = min_max([4, 12, 7, 9])
```

Derselbe Unpacking-Mechanismus ermöglicht den eleganten
**Variablentausch ohne Hilfsvariable**: `a, b = b, a`. Und weil Tupel
(anders als Listen) **hashbar** sind, eignen sie sich als
Dictionary-Schlüssel, z. B. für Koordinaten: `{(0, 0): 0, (3, 4): 5}`.

**Falle:** `x = (5)` ist **kein** Tupel, nur eine Zahl in Klammern –
für ein Ein-Element-Tupel braucht es ein Komma: `y = (5,)`.

### [13_sets](13_sets/aufgabe.md) – Sets

Ein `set` enthält jedes Element nur **einmal** und ist **ungeordnet**
(kein Index, keine feste Reihenfolge):

```python
zahlen = {1, 2, 2, 3, 3, 3}
print(zahlen)   # {1, 2, 3} - Duplikate verschwinden automatisch
```

> Achtung: `{}` allein erzeugt ein **leeres Dictionary**, kein leeres
> Set – dafür braucht es `set()`.

Mengenoperationen: `|` Vereinigung, `&` Schnittmenge, `-` Differenz,
`^` symmetrische Differenz:

```python
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)   # {1, 2, 3, 4, 5, 6}
print(a & b)   # {3, 4}
print(a - b)   # {1, 2}
```

### [14_exceptions](14_exceptions/aufgabe.md) – try/except

Ohne Behandlung bricht ein Laufzeitfehler das ganze Programm ab. Mit
`try`/`except` fangt ihr ihn gezielt ab:

```python
try:
    zahl = int("abc")
except ValueError:
    print("Das war keine gültige Zahl.")
```

Verschiedene Probleme lösen verschiedene Exception-**Typen** aus
(`ValueError`, `ZeroDivisionError`, `IndexError`, ...) – ihr könnt
gezielt nur den erwarteten Typ abfangen, mehrere Typen in einem
`except` mit Tupel, oder mehrere `except`-Blöcke nacheinander. `else`
läuft nur bei **Erfolg**, `finally` läuft **immer**:

```python
try:
    zahl = int("42")
except ValueError:
    print("Fehler beim Umwandeln")
else:
    print("Hat geklappt:", zahl)
finally:
    print("Das hier läuft immer.")
```

Mit `raise` löst ihr selbst einen Fehler aus, wenn ein Wert zwar
technisch gültig, aber inhaltlich unsinnig ist:

```python
def pruefe_alter(alter):
    if alter < 0:
        raise ValueError("Alter darf nicht negativ sein")
    return alter
```

### [15_dateien](15_dateien/aufgabe.md) – Dateien lesen und schreiben

`with open(pfad, modus, encoding="utf-8") as datei:` öffnet eine Datei
und schließt sie **automatisch** wieder – auch im Fehlerfall. Wichtige
Modi: `"w"` (schreiben, **überschreibt** die Datei komplett), `"r"`
(lesen), `"a"` (anhängen, ohne bestehenden Inhalt zu löschen):

```python
with open("notizen.txt", "w", encoding="utf-8") as datei:
    datei.write("Erste Notiz\n")

with open("notizen.txt", "r", encoding="utf-8") as datei:
    inhalt = datei.read()          # kompletter Inhalt als ein String

with open("notizen.txt", "r", encoding="utf-8") as datei:
    for zeile in datei:             # zeilenweise iterieren
        print(zeile.strip())        # strip() entfernt den Zeilenumbruch \n
```

Existiert die Datei beim Lesen nicht, löst `open()` einen
`FileNotFoundError` aus – abfangbar wie jeder andere Fehler aus
Block 14.

### [15_a_csv](15_a_csv/aufgabe.md) – CSV-Dateien

CSV (*Comma-Separated Values*) speichert Tabellenzeilen mit
kommagetrennten Spalten, meist mit Kopfzeile. Das `csv`-Modul bietet
zwei Ebenen: `csv.writer`/`csv.reader` arbeiten mit **Listen**,
`csv.DictReader`/`csv.DictWriter` mit **Dictionaries** (Bezug zu
Block 11):

```python
import csv

with open("personen.csv", "w", newline="", encoding="utf-8") as datei:
    schreiber = csv.writer(datei)
    schreiber.writerow(["name", "alter", "stadt"])   # Kopfzeile
    schreiber.writerow(["Anna", 23, "Hamburg"])

with open("personen.csv", "r", newline="", encoding="utf-8") as datei:
    for zeile in csv.DictReader(datei):
        print(zeile["name"], zeile["alter"])
```

`newline=""` bei `open()` ist wichtig – ohne dieses Argument fügt
Windows zusätzliche Leerzeilen ein. `writeheader()` schreibt die
Kopfzeile nur **einmal**, nicht bei jedem Anhängen (`"a"`). Werte aus
einer CSV-Datei sind **immer Strings** – für Berechnungen braucht es
`int()`/`float()`.

### [16_list_comprehensions](16_list_comprehensions/aufgabe.md) – List Comprehensions

Eine kompakte Schreibweise für "Schleife + `append()`":

```python
quadrate = []
for zahl in range(1, 6):
    quadrate.append(zahl ** 2)

# entspricht:
quadrate = [zahl ** 2 for zahl in range(1, 6)]
```

Mit Filterbedingung: `[zahl for zahl in range(1, 11) if zahl % 2 == 0]`.
Für eine Berechnung **pro Element** (statt Filtern) steht `if/else` vor
dem `for`: `["gerade" if z % 2 == 0 else "ungerade" for z in zahlen]`.
Dasselbe Prinzip funktioniert mit `{}` auch für Dictionaries
(`{name: len(name) for name in namen}`) und Sets
(`{buchstabe for buchstabe in "banane"}`).

### Die Klassen-Serie (Block 17, fünf Teile)

Objektorientierung wurde bewusst in fünf aufeinander aufbauenden
Schritten eingeführt, statt in einem einzigen großen Block –
durchgehendes Beispiel ist die Klasse `Schwein`.

#### [17_klassen](17_klassen/aufgabe.md) – Teil 1: Grundlagen

```python
class Schwein:
    def __init__(self, name, gewicht):
        self.name = name
        self.gewicht = gewicht

    def fuettern(self):
        self.gewicht += 1
```

`class Schwein:` legt eine neue Klasse an. `__init__` ist der
**Konstruktor** – läuft automatisch beim Erzeugen eines Objekts und
legt die Startwerte fest. `self` bezeichnet immer "dieses eine Objekt";
über `self.name` merkt sich jedes Objekt seine **eigenen** Werte.
Methoden werden über das Objekt aufgerufen: `schwein1.fuettern()`.
Erzeugt ihr mehrere Objekte, hat jedes seine eigenen, unabhängigen
Attribute – ganz ähnlich wie die unabhängigen Zähler-Closures aus
Block 9, nur über echte Objekte statt `nonlocal`.

#### [17_b_klassen_getter_setter](17_b_klassen_getter_setter/aufgabe.md) – Teil 2: Getter, Setter, Properties

Python kennt kein echtes `private` wie Java. Per **Konvention**
markiert ein führender Unterstrich ein Attribut als "nicht direkt von
außen anfassen": `self._gewicht`. Eine Getter-Methode liest kontrolliert,
eine Setter-Methode schreibt kontrolliert **mit Prüfung**:

```python
def gewicht_holen(self):
    return self._gewicht

def gewicht_setzen(self, neues_gewicht):
    if neues_gewicht < 0:
        raise ValueError("Gewicht darf nicht negativ sein")
    self._gewicht = neues_gewicht
```

Die pythonischere Variante ist `@property`/`@x.setter` – erlaubt
weiterhin normalen Attributzugriff (`schwein.gewicht`), führt im
Hintergrund aber Getter/Setter-Logik aus. Ein Property kann sogar
**read-only** sein (nur ein Getter, kein Setter) – ein Schreibversuch
löst dann `AttributeError` aus (ein *anderer* Fehlertyp als bei einer
Validierung über `raise ValueError`!):

```python
class SchweinProperty:
    def __init__(self, name, gewicht):
        self.name = name          # ruft den Setter auf -> wird geprueft
        self._gewicht = gewicht    # kein Setter -> direkt setzen

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, neuer_name):
        if neuer_name == "Elsa":
            raise ValueError("Name darf nicht 'Elsa' sein")
        self._name = neuer_name

    @property
    def gewicht(self):
        return self._gewicht       # kein @gewicht.setter -> read-only
```

**Wichtige Lektion:** Der direkte Zugriff `schwein._gewicht = 999`
funktioniert trotzdem anstandslos und **umgeht** die read-only-Property
komplett – der Unterstrich ist eben nur eine Konvention, kein echter
Schutz. "Read-only" in Python ist immer nur so sicher wie die
Disziplin, die öffentliche Schnittstelle (`.gewicht`) statt `._gewicht`
zu benutzen.

#### [17_c_klassen_konstruktor](17_c_klassen_konstruktor/aufgabe.md) – Teil 3: Konstruktor "überladen"

Python erlaubt nur **eine** `__init__` pro Klasse – anders als Java mit
mehreren Konstruktoren unterschiedlicher Parameteranzahl. Mit
Standardwerten (Prinzip aus Block 11a) lässt sich dieselbe Flexibilität
trotzdem erreichen:

```python
class Schwein:
    def __init__(self, name="Nobody", gewicht=10):
        self.name = name
        self.gewicht = gewicht

schwein1 = Schwein()                # beide Defaults
schwein2 = Schwein("Bello")         # gewicht bleibt Default
schwein3 = Schwein("Emma", 42)      # beide explizit
```

Ein Aufruf wie `Schwein(gewicht=99)` (nur das zweite Argument, per
**benanntem** Argument) funktioniert – `Schwein(99)` dagegen würde die
`99` positional dem **ersten** Parameter (`name`) zuweisen, also ein
Schwein mit `name=99` erzeugen.

#### [17_d_klassen_static_class](17_d_klassen_static_class/aufgabe.md) – Teil 4: Klassenattribute, @staticmethod, @classmethod

Ein Attribut direkt im Klassenkörper (nicht in `__init__`) gehört zur
**Klasse selbst** und wird von allen Instanzen geteilt:

```python
class Schwein:
    anzahl_schweine = 0   # Klassenattribut

    def __init__(self, name="Nobody", gewicht=10):
        self.name = name
        self.gewicht = gewicht
        Schwein.anzahl_schweine += 1   # WICHTIG: ueber den Klassennamen!

    @classmethod
    def anzahl(cls):
        return cls.anzahl_schweine

    @staticmethod
    def ist_realistisches_gewicht(gewicht):
        return 1 <= gewicht <= 500
```

Eine **Klassenmethode** (`@classmethod`, Parameter `cls` statt `self`)
bezieht sich auf die Klasse als Ganzes. Eine **statische Methode**
(`@staticmethod`) braucht weder `self` noch `cls` – eine Hilfsfunktion,
die nur thematisch in der Klasse "geparkt" ist. Beide sind über die
Klasse **und** über eine Instanz aufrufbar.

**Falle:** Schreibt ihr im Konstruktor stattdessen
`self.anzahl_schweine += 1`, entsteht dieselbe Shadowing-Mechanik wie
in Block 9/11a – es wird eine neue **Instanzvariable** erzeugt, die das
Klassenattribut nur für dieses eine Objekt verdeckt. Jedes Objekt zeigt
danach `anzahl_schweine = 1` statt eines gemeinsam hochgezählten Werts.

#### [17_e_klassen_dunder_slots](17_e_klassen_dunder_slots/aufgabe.md) – Teil 5: Dunder-Methoden und __slots__

Methoden mit doppeltem Unterstrich **vorne und hinten** (`__init__`,
`__str__`, `__repr__`, `__eq__`, `__len__`, `__del__`) heißen
**"Dunder"-Methoden** (*double underscore*, auch *Magic Methods*). Sie
sind **nicht** privat, sondern ein festes, von Python automatisch
genutztes Protokoll – nicht zu verwechseln mit der
`_attribut`-Konvention aus Teil 2 (ein Unterstrich) oder *Name
Mangling* bei `__attribut` (nur führende Unterstriche, ohne folgende –
wird intern zu `_Klasse__attribut` umbenannt, um
Vererbungskollisionen zu vermeiden).

Eigene Dunder-Methoden zu definieren ist der übliche Weg, damit sich
eine Klasse "wie ein eingebauter Typ" verhält:

```python
class Schwein:
    def __str__(self):
        return f"Schwein {self.name} ({self.gewicht} kg)"   # str(obj), print(obj)

    def __repr__(self):
        return f"Schwein(name={self.name!r}, gewicht={self.gewicht!r})"  # repr(obj)

    def __eq__(self, other):
        return self.name == other.name and self.gewicht == other.gewicht  # ==

    def __len__(self):
        return self.gewicht   # len(obj)
```

> **Zur Zeile `return f"Schwein(name={self.name!r}, ...)"`:** Das
> Konversionsflag `!r` sorgt dafür, dass `repr()` statt `str()`
> verwendet wird, um den Wert einzusetzen – bei Strings der Unterschied
> zwischen `Bello` und `'Bello'`. `__repr__` soll so aussehen, als
> könnte man es in den Interpreter eintippen und ein gleichwertiges
> Objekt zurückbekommen; ohne `!r` wäre `Schwein(name=Bello, ...)` kein
> gültiger Python-Ausdruck.

**Warnung zu `__del__`:** Läuft nicht zuverlässig zu einem
vorhersagbaren Zeitpunkt (abhängig vom Garbage Collector). Für
wichtiges Aufräumen lieber `with`/Context-Manager (Block 15) statt
`__del__`.

`__slots__` verhindert, dass ein Objekt nachträglich beliebige neue
Attribute bekommt:

```python
class Schwein:
    __slots__ = ("name", "gewicht")

schwein1 = Schwein("Bello", 50)
schwein1.farbe = "rosa"   # AttributeError: 'Schwein' object has no attribute 'farbe'
```

### [18_vererbung](18_vererbung/aufgabe.md) – Vererbung

Eine Klasse kann Eigenschaften und Methoden einer anderen übernehmen
und dabei einzelne Methoden überschreiben:

```python
class Tier:
    def __init__(self, name, gewicht):
        self.name = name
        self.gewicht = gewicht

    def laut(self):
        return "..."


class Schwein(Tier):
    def __init__(self, name, gewicht, rasse):
        super().__init__(name, gewicht)   # ruft Tier.__init__ auf
        self.rasse = rasse

    def laut(self):
        return "Oink!"     # Override: ueberschreibt Tier.laut()
```

`Schwein(Tier)` erbt alles von `Tier` – `name`, `gewicht` funktionieren
ohne eigene `__init__`. `super().__init__(...)` ruft die Elternklasse
auf, statt ihren Code zu duplizieren. `isinstance(schwein1, Tier)` ist
`True` – ein `Schwein` **ist auch ein** `Tier`. Eine einzige, nur in
`Tier` definierte Methode `info()` nutzt automatisch die jeweils
überschriebene `laut()`-Version des tatsächlichen Objekts – dieses
Verhalten nennt man **Polymorphismus**.

### [18_a_abstrakte_klassen](18_a_abstrakte_klassen/aufgabe.md) – Abstrakte Klassen und Interfaces

Mit `abc.ABC` und `@abstractmethod` lässt sich verhindern, dass eine
Basisklasse direkt instanziiert wird – sinnvoll, wenn "ein Tier ohne
festgelegte Art" inhaltlich keinen Sinn ergibt:

```python
from abc import ABC, abstractmethod

class Tier(ABC):
    def __init__(self, name, gewicht):
        self.name = name
        self.gewicht = gewicht

    @abstractmethod
    def laut(self):
        pass

Tier("X", 1)   # TypeError: Can't instantiate abstract class Tier ...
```

Java kennt mit `interface` ein eigenes Sprachkonstrukt: nur
Methodensignaturen, kein Zustand, und eine Klasse darf mehrere
Interfaces gleichzeitig implementieren, obwohl sie nur von einer
einzigen Klasse erben darf. Python hat kein eigenes
`interface`-Schlüsselwort, bildet dasselbe Konzept aber mit ABCs nach,
die **nur** abstrakte Methoden enthalten – und weil Python generell
**Mehrfachvererbung** erlaubt, kann eine Klasse problemlos mehrere
solcher "Interfaces" gleichzeitig implementieren:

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
    def fuettern(self):
        self.gewicht += 1
    # laut() wird NICHT implementiert -> Tier bleibt abstrakt
```

`isinstance(schwein1, Fuetterbar)` prüft dann eine **Fähigkeit**
unabhängig von der konkreten Klasse in der Hierarchie.

### [19_module](19_module/aufgabe.md) – Module

Jede `.py`-Datei ist bereits ein **Modul**:

```python
import mathe_helfer
print(mathe_helfer.quadrat(5))        # mit Praefix

from mathe_helfer import durchschnitt
print(durchschnitt([1, 2, 3]))        # ohne Praefix

import mathe_helfer as mh
print(mh.ist_gerade(4))               # mit Alias
```

Jedes Modul hat eine eingebaute Variable `__name__`: Beim **direkten**
Ausführen ist sie `"__main__"`, beim **Importieren** der Modulname.
Damit lässt sich Testcode einbauen, der nur beim direkten Ausführen
läuft:

```python
if __name__ == "__main__":
    print("Testlauf von mathe_helfer.py:")
```

Python bringt außerdem viele fertige Module mit (**Standardbibliothek**),
z. B. `math` (`math.sqrt(16)`) oder `random` (`random.randint(1, 6)`).

### [19_a_pakete](19_a_pakete/aufgabe.md) – Pakete

Ein **Paket** ist ein Ordner mit mehreren Modulen, markiert durch eine
Datei `__init__.py` (kann leer sein) – lässt sich beliebig
**kaskadieren** (Pakete in Paketen):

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

Innerhalb eines Pakets importiert man mit führendem Punkt `.` "aus
demselben Paket":

```python
# in tierwelt/saeugetiere/__init__.py
from .schwein import Schwein
from .kuh import Kuh
```

Das macht **Re-Exports** möglich – kürzere Importpfade für
Außenstehende: `from tierwelt.saeugetiere import Kuh` statt
`from tierwelt.saeugetiere.kuh import Kuh`. `__init__.py` läuft
automatisch beim **ersten** Import (egal von wo) und **nur dann** –
Python merkt sich bereits geladene Module in `sys.modules` und lädt sie
bei weiteren Imports nicht erneut.

### [20_generatoren](20_generatoren/aufgabe.md) – Generatoren (yield)

`yield` statt `return` macht aus einer Funktion einen **Generator**:
Der Aufruf führt den Code nicht sofort aus, sondern liefert ein
Generator-Objekt. Erst beim Iterieren läuft der Code bis zum nächsten
`yield`, **pausiert** dort, und setzt beim nächsten Schritt genau dort
fort – praktisch, weil nie eine komplette Liste im Speicher gehalten
werden muss:

```python
def quadratzahlen_bis(n):
    for zahl in range(1, n + 1):
        yield zahl ** 2

gen = quadratzahlen_bis(3)
print(next(gen))   # 1
print(next(gen))   # 4
print(next(gen))   # 9
print(next(gen))   # StopIteration!
```

Eine `for`-Schleife fängt `StopIteration` automatisch ab – deshalb
merkt man beim normalen Iterieren nichts davon. **Generator
Expressions** sind das Pendant zu List Comprehensions, nur mit runden
statt eckigen Klammern: `sum(zahl ** 2 for zahl in range(1, 11))`.

### [21_lambda](21_lambda/aufgabe.md) – Lambda-Funktionen

`lambda` erzeugt eine anonyme Kurzfunktion in einer Zeile, ohne `def`,
Namen oder `return` – der Ausdruck nach `:` wird automatisch
zurückgegeben:

```python
quadrat = lambda x: x ** 2   # entspricht: def quadrat(x): return x ** 2
```

Meist wird `lambda` direkt an Ort und Stelle übergeben, typischerweise
als `key`-Funktion bei `sorted()`, oder mit `map()`/`filter()`:

```python
personen = [("Anna", 23), ("Ben", 19), ("Clara", 31)]
sorted(personen, key=lambda person: person[1])   # nach Alter sortieren

zahlen = [1, 2, 3, 4]
quadrate = list(map(lambda x: x ** 2, zahlen))
gerade = list(filter(lambda x: x % 2 == 0, zahlen))
```

`map()`/`filter()` + `lambda` und List Comprehensions (Block 16) lösen
oft dasselbe Problem – die Comprehension ist meist besser lesbar. Für
`sorted(key=...)` gibt es dagegen **keine** Comprehension-Alternative –
dort ist `lambda` der Standardweg.

---

## Ausblick: mögliche weitere Themen

Im Kursverlauf wurden folgende Themen bereits als sinnvolle nächste
Schritte besprochen, aber noch nicht als eigener Block umgesetzt:

- **Rekursion** – Funktionen, die sich selbst aufrufen (Fakultät,
  Fibonacci)
- **Eigene Dekoratoren** – naheliegende Fortsetzung, nachdem
  `@staticmethod`, `@classmethod` und `@property` bereits *benutzt*
  wurden (Block 17b/17d)
- **Testing mit `unittest`** – die vorhandenen `loesung.py`-Beispiele
  systematisch mit echten Tests statt manuellem Ausgabevergleich
  prüfen

---

## Vertiefung: Exceptions in Python – vordefiniert und selbst erstellt

Diese Übersicht war als zweiter Diskussionspunkt für dieses Dokument
vorgesehen und steht bewusst am Ende.

### Vordefinierte (eingebaute) Exceptions

Python bringt eine ganze Hierarchie eingebauter Exception-Klassen mit
(letztlich alle von `BaseException` abgeleitet, praktisch relevant ist
meist `Exception` als gemeinsame Basis). Die wichtigsten, alltäglichen:

| Exception | Wann |
|---|---|
| `ValueError` | Wert hat richtigen Typ, aber ungültigen Inhalt (`int("abc")`) |
| `TypeError` | Operation auf falschem Typ (`"5" + 5`) |
| `ZeroDivisionError` | Division/Modulo durch 0 |
| `IndexError` | Listen-/Tupel-Index außerhalb des gültigen Bereichs |
| `KeyError` | Dictionary-Zugriff auf nicht vorhandenen Schlüssel (`d["x"]` statt `d.get("x")`) |
| `AttributeError` | Zugriff auf nicht existierendes Attribut/Methode (siehe auch die read-only-Property in Block 17b) |
| `NameError` | Name nicht definiert (siehe Block 9) |
| `UnboundLocalError` | Spezialfall von `NameError` – lokale Variable vor Zuweisung gelesen (Block 9) |
| `FileNotFoundError` | Datei bei `open()` nicht gefunden (siehe Block 15) |
| `ImportError` / `ModuleNotFoundError` | Modul kann nicht importiert werden (siehe Block 19) |
| `StopIteration` | Iterator/Generator ist erschöpft (siehe Block 20) |
| `RecursionError` | Zu tiefe Rekursion |
| `KeyboardInterrupt` | Nutzer bricht mit Strg+C ab (Achtung: erbt von `BaseException`, nicht `Exception`) |

Die volle Hierarchie zeigt `help("builtins")` oder die offizielle
Python-Dokumentation zu eingebauten Exceptions.

### Eigene Exceptions erstellen

Man leitet eine neue Klasse von `Exception` (oder einer passenderen
eingebauten Klasse) ab – meist reicht ein leerer Klassenkörper mit
`pass`, da die ganze Fehler-Mechanik schon von `Exception` geerbt wird:

```python
class UngueltigesAlterError(Exception):
    pass
```

Verwendung genau wie bei eingebauten Fehlern, mit `raise`:

```python
def pruefe_alter(alter):
    if alter < 0:
        raise UngueltigesAlterError(f"Alter darf nicht negativ sein: {alter}")
    return alter

try:
    pruefe_alter(-5)
except UngueltigesAlterError as fehler:
    print("Fehler:", fehler)
```

**Warum eine eigene Klasse statt einfach `ValueError`?**

- Der Aufrufer kann eure Fehler gezielt von generischen `ValueError`s
  unterscheiden (`except UngueltigesAlterError` statt `except
  ValueError`, was auch andere, unerwartete Fälle mit abfangen würde).
- Der Fehlername selbst dokumentiert bereits, was schiefgelaufen ist.

**Von der passenden Basisklasse erben**, nicht immer nur von
`Exception`: Wenn euer Fehler wirklich ein Sonderfall eines
`ValueError` ist, ist `class UngueltigesAlterError(ValueError): pass`
oft sinnvoller – dann fängt sowohl `except UngueltigesAlterError` als
auch `except ValueError` ihn ab. Das ist dieselbe Vererbungslogik, die
in Block 18 am Beispiel von `Tier`, `Schwein` und `Kuh` behandelt wird
– nur angewendet auf Pythons eigene Exception-Hierarchie.
