# Block 16 – List Comprehensions

## Ziel

Ihr lernt eine kompakte Schreibweise kennen, um Listen (und ähnlich
auch Dictionaries/Sets) direkt aus einer Schleife mit optionaler
Bedingung zu erzeugen – statt sie mit `for` und `append()` Schritt für
Schritt aufzubauen.

## Ausgangslage

Ihr habt Block 7 (Listen), Block 11 (Dictionaries) und Block 13 (Sets)
abgeschlossen. Ihr habt die Datei `vorlage.py` aus diesem Ordner.

## Hintergrund

### 1. Die klassische Schleife

So habt ihr in Block 7 eine Liste aufgebaut:

```python
quadrate = []
for zahl in range(1, 6):
    quadrate.append(zahl ** 2)
```

### 2. Dasselbe als List Comprehension

```python
quadrate = [zahl ** 2 for zahl in range(1, 6)]
```

Beide Varianten liefern `[1, 4, 9, 16, 25]` – die Comprehension ist nur
eine kompaktere Schreibweise für genau dasselbe Muster (Schleife +
`append()`).

### 3. Mit Filterbedingung

```python
gerade = [zahl for zahl in range(1, 11) if zahl % 2 == 0]
# entspricht:
gerade = []
for zahl in range(1, 11):
    if zahl % 2 == 0:
        gerade.append(zahl)
```

### 4. if/else als Teil des Ausdrucks

Wollt ihr für **jedes** Element etwas anderes berechnen (statt zu
filtern), steht das `if/else` **vor** dem `for`:

```python
kategorien = ["gerade" if zahl % 2 == 0 else "ungerade" for zahl in range(1, 6)]
# ['ungerade', 'gerade', 'ungerade', 'gerade', 'ungerade']
```

### 5. Dict- und Set-Comprehensions

Dasselbe Prinzip funktioniert mit `{}` auch für Dictionaries (mit
`schlüssel: wert`) und Sets:

```python
laengen = {name: len(name) for name in ["Anna", "Ben", "Clara"]}
# {'Anna': 4, 'Ben': 3, 'Clara': 5}

eindeutig = {buchstabe for buchstabe in "banane"}
# {'b', 'a', 'n', 'e'}
```

## Pflichtteil

1. Baut `quadrate` einmal mit einer klassischen `for`-Schleife und
   einmal mit einer List Comprehension (Zahlen 1 bis 5) und gebt beide
   Listen aus – sie müssen identisch sein.
2. Filtert aus `zahlen = [3, 8, 12, 5, 20, 7, 14]` mit einer List
   Comprehension nur die geraden Zahlen und gebt das Ergebnis aus.
3. Erzeugt aus `woerter = ["Python", "ist", "cool"]` mit einer List
   Comprehension eine Liste der jeweiligen Wortlängen.
4. Erzeugt mit einer List Comprehension und if/else für
   `zahlen = [3, 8, 12, 5, 20]` eine Liste mit `"gerade"`/`"ungerade"`
   pro Zahl.
5. Erzeugt aus `namen = ["Anna", "Ben", "Clara"]` mit einer Dict
   Comprehension ein Dictionary, das jeden Namen auf seine Länge
   abbildet.

## Erwartete Ausgabe (Beispiel)

```
[1, 4, 9, 16, 25]
[1, 4, 9, 16, 25]
[8, 12, 20, 14]
[6, 3, 4]
['ungerade', 'gerade', 'gerade', 'ungerade', 'gerade']
{'Anna': 4, 'Ben': 3, 'Clara': 5}
```

## Erweiterung

Erzeugt mit einer Set Comprehension aus einem Satz
`satz = "der schnelle fuchs springt"` die Menge aller eindeutigen
Buchstaben – ohne das Leerzeichen (Tipp: `if buchstabe != " "`).
