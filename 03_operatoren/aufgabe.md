# Block 3 – Operatoren & Ausdrücke

## Ziel

Ihr lernt die wichtigsten Operatoren in Python kennen: Rechenoperatoren,
Vergleichsoperatoren und die Verknüpfung von Strings.

## Ausgangslage

Ihr habt Block 2 abgeschlossen und wisst, wie man Variablen mit
verschiedenen Datentypen anlegt. Ihr habt die Datei `vorlage.py` aus
diesem Ordner.

## Pflichtteil

1. Legt zwei Variablen `a` und `b` mit ganzzahligen Werten an (z. B.
   `a = 17`, `b = 5`).
2. Berechnet und gebt aus:
   - Summe (`+`), Differenz (`-`), Produkt (`*`)
   - Division (`/`), Ganzzahldivision (`//`), Rest (`%`)
   - Potenz (`**`)
3. Vergleicht `a` und `b` mit `==`, `!=`, `<`, `>`, `<=`, `>=` und gebt
   jeweils das Ergebnis (`True`/`False`) aus.
4. Legt zwei Variablen `vorname` und `nachname` an und verknüpft sie mit
   `+` sowie über einen f-String zu einem vollständigen Namen.

## Erwartete Ausgabe (Beispiel)

```
Summe: 22
Differenz: 12
Produkt: 85
Division: 3.4
Ganzzahldivision: 3
Rest: 2
Potenz: 1419857
a == b: False
a != b: True
a < b: False
a > b: True
a <= b: False
a >= b: True
Voller Name: Anna Meier
```

(Eure Werte weichen je nach `a`, `b`, `vorname`, `nachname` ab.)

## Erweiterung

Erweitert das Skript so, dass `a` und `b` per `input()` abgefragt und mit
`int()` in Zahlen umgewandelt werden, bevor die Berechnungen laufen.
