# Block 15 – Dateien lesen und schreiben

## Ziel

Ihr lernt, wie man mit `open()` und `with` Textdateien schreibt,
komplett oder zeilenweise liest und Inhalte anhängt, ohne bestehende
Daten zu verlieren.

## Ausgangslage

Ihr habt Block 14 (Exceptions) abgeschlossen – `FileNotFoundError`
kommt in diesem Block wieder vor. Ihr habt die Datei `vorlage.py` aus
diesem Ordner.

## Hintergrund

### 1. Datei schreiben mit with

```python
with open("notizen.txt", "w", encoding="utf-8") as datei:
    datei.write("Erste Notiz\n")
    datei.write("Zweite Notiz\n")
```

`with` sorgt dafür, dass die Datei **automatisch geschlossen wird** –
auch wenn dabei ein Fehler auftritt. Ohne `with` müsstet ihr
`datei.close()` selbst aufrufen und könntet das im Fehlerfall
vergessen.

Der Modus `"w"` (write) **überschreibt** eine vorhandene Datei
komplett!

### 2. Datei komplett lesen

```python
with open("notizen.txt", "r", encoding="utf-8") as datei:
    inhalt = datei.read()
print(inhalt)
```

### 3. Datei zeilenweise lesen

Ein geöffnetes Dateiobjekt lässt sich direkt mit `for` durchlaufen –
jede Zeile enthält dabei noch den Zeilenumbruch `\n` am Ende, den man
meist mit `strip()` entfernt:

```python
with open("notizen.txt", "r", encoding="utf-8") as datei:
    for zeile in datei:
        print(zeile.strip())
```

### 4. Anhängen statt überschreiben

Der Modus `"a"` (append) hängt Text ans Ende der Datei an, ohne den
bisherigen Inhalt zu löschen:

```python
with open("notizen.txt", "a", encoding="utf-8") as datei:
    datei.write("Dritte Notiz\n")
```

### 5. Fehlerbehandlung beim Lesen

Existiert die Datei nicht, löst `open(..., "r")` einen
`FileNotFoundError` aus – genau das lässt sich mit `try`/`except` aus
Block 14 abfangen.

## Pflichtteil

1. Schreibt mit `with open("notizen.txt", "w", ...)` mindestens drei
   Zeilen in eine Datei.
2. Lest die Datei komplett mit `read()` und gebt den Inhalt aus.
3. Lest die Datei erneut, diesmal zeilenweise mit `for zeile in
   datei:`, entfernt mit `strip()` den Zeilenumbruch und gebt jede
   Zeile nummeriert aus (z. B. `1: Erste Notiz`).
4. Hängt mit Modus `"a"` eine weitere Zeile an die Datei an. Lest die
   Datei danach erneut komplett ein und gebt sie aus – die neue Zeile
   muss enthalten sein, die alten dürfen nicht verloren gegangen sein.
5. Schreibt eine Funktion `lese_datei_sicher(pfad)`, die den Inhalt der
   Datei unter `pfad` zurückgibt. Tritt ein `FileNotFoundError` auf,
   gebt eine Fehlermeldung aus und gebt `None` zurück. Testet die
   Funktion mit einem Dateinamen, den es nicht gibt.

## Erwartete Ausgabe (Beispiel)

```
Erste Notiz
Zweite Notiz
Dritte Notiz

1: Erste Notiz
2: Zweite Notiz
3: Dritte Notiz
Erste Notiz
Zweite Notiz
Dritte Notiz
Vierte Notiz

Datei 'gibt_es_nicht.txt' wurde nicht gefunden.
None
```

## Erweiterung

Schreibt eine Funktion `zaehle_woerter(pfad)`, die eine Datei einliest
und die Gesamtzahl aller Wörter (über alle Zeilen hinweg, mit
`split()`) zurückgibt.
