# Block 8 – Funktionen

## Ziel

Ihr lernt, eigenen Code mit `def` in Funktionen zu kapseln, Parameter
zu übergeben und mit `return` Ergebnisse zurückzugeben – statt Code
immer wieder zu wiederholen.

## Ausgangslage

Ihr habt Block 7 (Listen) abgeschlossen. Ihr habt die Datei
`vorlage.py` aus diesem Ordner.

## Hintergrund: Funktionen ohne Rückgabewert und `pass`

Nicht jede Funktion muss mit `return` etwas zurückgeben – manche
Funktionen sollen nur etwas *tun* (z. B. etwas ausgeben) und haben
keinen sinnvollen Rückgabewert. Fehlt `return`, gibt Python
automatisch `None` zurück.

`pass` ist eine Anweisung, die **nichts** tut. Sie wird gebraucht, wenn
Python syntaktisch einen Block erwartet (z. B. den Rumpf einer
Funktion), ihr aber noch keinen Code dafür habt – etwa als Platzhalter
für später.

## Pflichtteil

1. Schreibt eine Funktion `ist_gerade(zahl)`, die `True` zurückgibt,
   wenn `zahl` gerade ist, sonst `False`. Testet sie mit mehreren
   Aufrufen und `print()`.
2. Schreibt eine Funktion `summe(zahlen)`, die eine Liste von Zahlen
   entgegennimmt und die Summe zurückgibt (wie in Block 7, jetzt aber
   als wiederverwendbare Funktion).
3. Schreibt eine Funktion `groesste(zahlen)`, die das größte Element
   einer Liste zurückgibt.
4. Schreibt eine Funktion `begruessung(name, hoeflich=True)` mit einem
   Parameter, der einen Standardwert hat: Bei `hoeflich=True` gibt sie
   `"Guten Tag, {name}!"` zurück, sonst `"Hi {name}!"`. Ruft sie einmal
   mit und einmal ohne den zweiten Parameter auf.
5. Schreibt eine Funktion `zeige_zahlen(zahlen)` **ohne `return`**, die
   für jede Zahl der Liste eine eigene `print()`-Zeile ausgibt. Ruft sie
   auf und gebt zusätzlich `print(zeige_zahlen(zahlen))` aus – so seht
   ihr, dass eine Funktion ohne `return` automatisch `None`
   zurückgibt.
6. Legt eine Funktion `spaeter_fertig()` an, die noch nicht
   ausprogrammiert ist. Da ein Funktionsrumpf nicht leer sein darf,
   verwendet dafür das Schlüsselwort `pass` als Platzhalter. Ruft die
   Funktion auf – es passiert nichts, aber es gibt auch keinen Fehler.

## Erwartete Ausgabe (Beispiel)

```
ist_gerade(4): True
ist_gerade(7): False
Summe: 37
Größte Zahl: 12
Guten Tag, Anna!
Hi Ben!
4
12
7
9
5
None
```

## Erweiterung

Schreibt eine Funktion `filter_gerade(zahlen)`, die aus einer Liste nur
die geraden Zahlen als neue Liste zurückgibt. Nutzt dabei eure
Funktion `ist_gerade()` wieder, statt die Prüfung neu zu schreiben.
