# Block 10 – Strings vertiefen

## Ziel

Ihr lernt wichtige String-Methoden und das Slicing kennen, um Texte zu
zerlegen, zusammenzusetzen und zu durchsuchen.

## Ausgangslage

Ihr habt Block 7 (Listen) abgeschlossen und wisst, wie man mit Indizes
(`[0]`, `[-1]`) auf Elemente zugreift – das funktioniert bei Strings
genauso. Ihr habt die Datei `vorlage.py` aus diesem Ordner.

## Pflichtteil

1. Legt einen Satz `text = "Python macht richtig viel Spaß"` an.
   - Gebt den Satz in Großbuchstaben aus (`upper()`).
   - Gebt den Satz in Kleinbuchstaben aus (`lower()`).
   - Gebt aus, ob das Wort `"Spaß"` im Satz vorkommt (Operator `in`).
2. Zerlegt `text` mit `split()` in eine Liste von Wörtern und gebt die
   Liste sowie die Anzahl der Wörter (`len()`) aus.
3. Fügt die Wörter aus Aufgabe 2 mit `"-".join(...)` wieder zu einem
   einzigen String zusammen und gebt ihn aus.
4. Übt Slicing an `text`:
   - Gebt die ersten 6 Zeichen aus (`text[0:6]`).
   - Gebt die letzten 5 Zeichen aus (`text[-5:]`).
   - Gebt den Text in umgekehrter Reihenfolge aus (`text[::-1]`).
5. Legt eine Variable `name = "  Anna  "` mit überflüssigen Leerzeichen
   an, entfernt sie mit `strip()` und gebt das Ergebnis (mit `[...]`
   drumherum) aus, damit die entfernten Leerzeichen sichtbar werden.

## Erwartete Ausgabe (Beispiel)

```
PYTHON MACHT RICHTIG VIEL SPASS
python macht richtig viel spaß
'Spaß' kommt vor: True
['Python', 'macht', 'richtig', 'viel', 'Spaß']
Anzahl Wörter: 5
Python-macht-richtig-viel-Spaß
Python
 Spaß
ßapS leiv githcir thcam nohtyP
[Anna]
```

(`upper()`/`lower()` wandeln `ß` je nach Python-Version unterschiedlich
um – kleine Abweichungen bei Umlauten sind normal.)

## Erweiterung

Schreibt eine Funktion `zaehle_vokale(wort)`, die zählt, wie oft die
Buchstaben `a`, `e`, `i`, `o`, `u` (klein- und großgeschrieben) in
`wort` vorkommen, und die Anzahl zurückgibt. Testet sie mit mehreren
Wörtern.
