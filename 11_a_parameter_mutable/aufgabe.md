# Block 11a – Container als Funktionsparameter: mutable/immutable und "Überladen" simulieren

## Ziel

Ihr versteht, wie sich veränderliche (*mutable*: `list`, `dict`, `set`)
und unveränderliche (*immutable*: `int`, `float`, `str`, `bool`,
`tuple`) Objekte unterscheiden, wenn sie als Parameter an Funktionen
übergeben werden. Außerdem lernt ihr, wie man mit einem Dictionary als
Parameter flexible Funktionsschnittstellen baut – als Ersatz für die
"Funktionsüberladung" (mehrere Methoden gleichen Namens mit
unterschiedlichen Parametern), die es z. B. in Java gibt, in Python
aber nicht existiert.

## Ausgangslage

Ihr habt Block 8 (Funktionen), Block 9 (Scopes) und Block 11
(Dictionaries) abgeschlossen. Ihr habt die Datei `vorlage.py` aus
diesem Ordner.

## Hintergrund

### 1. Parameterübergabe in Python

Wenn ihr eine Funktion aufruft, wird der Parametername innerhalb der
Funktion an **dasselbe Objekt** gebunden, das ihr beim Aufruf
übergeben habt (kein Kopieren!). Was innerhalb der Funktion damit
passiert, hängt davon ab, ob das Objekt *mutable* oder *immutable*
ist.

### 2. Immutable Objekte: Neuzuweisung wirkt nicht nach außen

`int`, `float`, `str`, `bool` und `tuple` lassen sich nicht verändern.
Eine Zuweisung wie `zahl = zahl * 2` innerhalb einer Funktion erzeugt
– wie schon in Block 9 (Scopes) gesehen – lediglich eine **neue
lokale** Variable, die den Parameter *verdeckt*. Das Original bleibt
unangetastet:

```python
def verdopple_versuch(zahl):
    zahl = zahl * 2   # neue lokale Bindung, betrifft nur die Funktion
    print("innen:", zahl)

n = 5
verdopple_versuch(n)
print("außen:", n)   # immer noch 5!
```

### 3. Mutable Objekte: Inhalt verändern wirkt nach außen

`list`, `dict` und `set` lassen sich **verändern**, ohne dass eine neue
Zuweisung nötig ist – z. B. mit `append()` oder `liste[i] = ...`.
Da Parameter und Argument auf dasselbe Objekt zeigen, ist eine solche
Änderung **auch außerhalb der Funktion sichtbar**:

```python
def fuege_hinzu(liste, element):
    liste.append(element)   # veraendert das Objekt selbst

einkaufsliste = ["Milch"]
fuege_hinzu(einkaufsliste, "Brot")
print(einkaufsliste)   # ['Milch', 'Brot']  - die Aenderung ist sichtbar!
```

### 4. Vorsicht, Falle: Neuzuweisung ist etwas anderes als Verändern!

Auch bei mutable Objekten gilt: Eine **Neuzuweisung** des Parameters
(`liste = [...]`) erzeugt – genau wie bei immutable Objekten – nur eine
neue lokale Bindung. Sie ersetzt nicht das Original:

```python
def ersetze_liste(liste):
    liste = ["Neu", "Anders"]   # neue lokale Bindung, NICHT dasselbe Objekt
    print("innen:", liste)

einkaufsliste = ["Milch"]
ersetze_liste(einkaufsliste)
print("außen:", einkaufsliste)   # immer noch ['Milch']!
```

Merksatz: **Verändern** (`append()`, `liste[i] = ...`,
`dict[key] = ...`) wirkt nach außen. **Neuzuweisen** (`=`) wirkt nie
nach außen – egal ob mutable oder immutable.

### 5. "Überladen" simulieren mit einem Dictionary als Parameter

In Java könnt ihr dieselbe Methode mehrfach mit unterschiedlichen
Parameterlisten definieren (*Overloading*). Python erlaubt das nicht –
eine zweite `def` mit demselben Namen überschreibt einfach die erste.
Eine gängige Alternative: Ihr übergebt **ein einziges Dictionary** mit
beliebigen, optionalen Schlüsseln und lest die Werte mit `.get(...,
standard)` aus:

```python
def erstelle_auto(daten):
    marke = daten.get("marke", "unbekannt")
    farbe = daten.get("farbe", "weiß")
    ps = daten.get("ps", 100)
    print(f"{marke} in {farbe} mit {ps} PS")

erstelle_auto({"marke": "VW"})
erstelle_auto({"marke": "Audi", "farbe": "rot", "ps": 200})
```

Beide Aufrufe nutzen dieselbe Funktion mit "unterschiedlich vielen
Angaben" – genau das, was in Java mehrere überladene Methoden leisten
würden.

## Pflichtteil

1. Schreibt `verdopple_versuch(zahl)` wie im Beispiel oben. Ruft sie
   mit `n = 5` auf und gebt `n` davor und danach aus.
2. Schreibt `fuege_hinzu(liste, element)` wie im Beispiel oben. Ruft
   sie mit einer Liste `einkaufsliste = ["Milch"]` auf und gebt die
   Liste danach aus.
3. Schreibt `ersetze_liste(liste)` wie im Beispiel oben (Neuzuweisung
   statt Verändern). Ruft sie ebenfalls mit `einkaufsliste` auf und
   zeigt, dass sich außen **nichts** ändert.
4. Schreibt eine Funktion `aktualisiere_preis(preise, artikel,
   neuer_preis)`, die im übergebenen Dictionary `preise[artikel] =
   neuer_preis` setzt. Ruft sie mit einem Dictionary
   `preise = {"Apfel": 0.50, "Brot": 2.20}` auf und gebt `preise`
   danach aus – die Änderung muss sichtbar sein.
5. Schreibt `erstelle_auto(daten)` wie im Beispiel oben. Ruft sie
   dreimal mit unterschiedlich vollständigen Dictionaries auf (nur
   `marke`; `marke` + `farbe`; alle drei Schlüssel).

## Erwartete Ausgabe (Beispiel)

```
innen: 10
außen: 5
['Milch', 'Brot']
innen: ['Neu', 'Anders']
außen: ['Milch', 'Brot']
{'Apfel': 0.5, 'Brot': 2.2, 'Milch': 1.1}
VW in weiß mit 100 PS
Audi in rot mit 100 PS
BMW in blau mit 250 PS
```

## Erweiterung

Baut `erstelle_auto()` mit `**daten` statt eines expliziten
Dictionary-Parameters nach (Python sammelt dabei alle übergebenen
Schlüsselwort-Argumente automatisch in einem Dictionary namens
`daten`):

```python
def erstelle_auto_kwargs(**daten):
    marke = daten.get("marke", "unbekannt")
    # ... Rest wie gehabt

erstelle_auto_kwargs(marke="VW")
erstelle_auto_kwargs(marke="Audi", farbe="rot", ps=200)
```

Ruft eure Version genauso wie im Beispiel auf und vergleicht: Was ist
der Unterschied im Aufruf im Vergleich zu Aufgabe 5 (Dictionary
explizit vs. `**kwargs`)?
