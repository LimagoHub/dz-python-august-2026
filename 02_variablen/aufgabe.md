# Block 2 – Variablen & Datentypen

## Ziel

Ihr lernt die grundlegenden Datentypen in Python kennen (`int`, `float`,
`str`, `bool`), legt eigene Variablen an und gebt sie formatiert aus.

## Ausgangslage

Ihr habt Block 1 abgeschlossen und ein lauffähiges PyCharm-Projekt. Ihr
habt die Datei `vorlage.py` aus diesem Ordner.

## Pflichtteil

1. Legt in `vorlage.py` Variablen für folgende Angaben an:
   - `name` (Text)
   - `alter` (ganze Zahl)
   - `groesse_m` (Kommazahl, Körpergröße in Metern)
   - `ist_student` (Wahrheitswert)
2. Gebt alle vier Werte mit je einem eigenen `print()` aus. Nutzt dafür
   einen f-String, z. B. `print(f"Name: {name}")`.
3. Gebt zusätzlich mit `type()` den Datentyp jeder Variable aus.

## Erwartete Ausgabe (Beispiel)

```
Name: Anna
Alter: 23
Größe: 1.72
Ist Student: True
<class 'str'> <class 'int'> <class 'float'> <class 'bool'>
```

(Eure Werte weichen natürlich ab.)

## Erweiterung

Erweitert das Skript so, dass `alter` und `groesse_m` per `input()`
abgefragt werden. Denkt daran, dass `input()` immer einen Text (`str`)
liefert – wandelt die Eingabe mit `int()` bzw. `float()` in den
passenden Datentyp um.
