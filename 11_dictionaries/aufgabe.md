# Block 11 – Dictionaries

## Ziel

Ihr lernt die Datenstruktur `dict` kennen: Schlüssel-Wert-Paare
anlegen, darauf zugreifen, sie verändern und über sie iterieren.

## Ausgangslage

Ihr habt Block 7 (Listen) abgeschlossen und wisst, wie man mit `for`
über eine Sammlung von Werten iteriert. Ihr habt die Datei
`vorlage.py` aus diesem Ordner.

## Pflichtteil

1. Legt ein Dictionary `person` an mit den Schlüsseln `"name"`,
   `"alter"` und `"stadt"` und passenden Werten.
2. Gebt den Wert zu `"name"` einmal mit `person["name"]` und einmal mit
   `person.get("name")` aus.
3. Gebt mit `person.get("beruf", "unbekannt")` einen Wert für einen
   nicht vorhandenen Schlüssel aus (Standardwert, kein `KeyError`).
4. Fügt dem Dictionary einen neuen Schlüssel `"beruf"` mit Wert hinzu
   und ändert den Wert von `"alter"`.
5. Gebt mit einer `for`-Schleife und `.items()` alle Schlüssel-Wert-Paare
   im Format `Schlüssel: Wert` aus.
6. Prüft mit dem Operator `in`, ob der Schlüssel `"stadt"` im
   Dictionary vorhanden ist, und gebt das Ergebnis aus.

## Erwartete Ausgabe (Beispiel)

```
Anna
Anna
unbekannt
name: Anna
alter: 24
stadt: Hamburg
beruf: Entwicklerin
'stadt' vorhanden: True
```

(Werte hängen von den gewählten Angaben ab.)

## Erweiterung

Legt ein Dictionary `noten` an, das Namen (Schlüssel) auf eine Liste
von Zahlen (Noten, Werte) abbildet, z. B.
`{"Anna": [1, 2, 1], "Ben": [3, 2, 4]}`. Schreibt eine Funktion
`durchschnitt(noten_liste)`, die den Notendurchschnitt einer Liste
berechnet, und gebt mit einer `for`-Schleife über `.items()` für jede
Person Namen und Durchschnitt aus.
