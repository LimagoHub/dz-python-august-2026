# Block 6 – Vom Struktogramm zum Python-Programm: Zahlenraten

## Ziel

Ihr setzt ein gegebenes Struktogramm **1:1** in Python-Code um. Es geht
darum, eine Ablaufbeschreibung (unabhängig von jeder Programmiersprache)
korrekt in lauffähigen Programmcode zu übersetzen.

## Ausgangslage

Ihr habt Block 5 (Schleifen) abgeschlossen und kennt `for`, `while`,
`if`/`elif`/`else` und `input()`. Ihr habt die Datei `vorlage.py` aus
diesem Ordner.

## Das Struktogramm

![Struktogramm Zahlenraten](struktogramm.svg)

Wichtig beim Lesen: Die äußere Schleife ist **fußgesteuert**
("wiederhole, bis ..."), d. h. der Schleifenrumpf wird mindestens
einmal ausgeführt, bevor die Bedingung geprüft wird. Python kennt kein
`do-while` – so etwas baut man mit `while True:` und einem `break` am
Ende des Rumpfs nach, sobald die Abbruchbedingung erfüllt ist.

## Pflichtteil

Setzt das Struktogramm vollständig und in der dort dargestellten
Reihenfolge in `vorlage.py` um:

1. `zufallszahl` fest auf `623` setzen.
2. Schleife mit `while True:`, die pro Durchlauf
   - zur Eingabe auffordert,
   - den Versuch per `input()` einliest und mit `int()` in eine Zahl
     umwandelt,
   - bei `versuch < zufallszahl` eine "zu klein"-Meldung ausgibt,
   - bei `versuch > zufallszahl` eine "zu groß"-Meldung ausgibt,
   - bei Treffer (`versuch == zufallszahl`) die Schleife mit `break`
     verlässt.
3. Nach der Schleife die Erfolgsmeldung aus dem Struktogramm ausgeben.

## Erwartete Ausgabe (Beispiel)

```
Bitte geben Sie eine Zahl zwischen 1 und 1000 ein.
500
Ihre Zahl ist zu klein
Bitte geben Sie eine Zahl zwischen 1 und 1000 ein.
700
Ihre Zahl ist zu groß
Bitte geben Sie eine Zahl zwischen 1 und 1000 ein.
623
Sie haben die Zahl geraten
```

## Erweiterung

Zählt mit einer Variable `versuche`, wie viele Eingaben nötig waren,
und gebt die Anzahl am Ende zusammen mit der Erfolgsmeldung aus.
