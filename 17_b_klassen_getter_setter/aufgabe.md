# Block 17b – Klassen & Objekte (Teil 2: Getter und Setter)

## Ziel

Ihr erweitert die `Schwein`-Klasse aus Block 17 um **kontrollierten**
Zugriff auf ihre Attribute: Getter-Methoden zum Lesen, Setter-Methoden
zum Schreiben – inklusive Prüfung, ob ein neuer Wert überhaupt gültig
ist.

## Ausgangslage

Ihr habt Block 17 (Klassen Teil 1: `Schwein` mit `name`, `gewicht` und
`fuettern()`) sowie Block 14 (Exceptions, `raise`) abgeschlossen. Ihr
habt die Datei `vorlage.py` aus diesem Ordner.

## Hintergrund

### 1. Das Problem mit direktem Attributzugriff

In Block 17 konntet ihr `schwein1.gewicht` direkt lesen **und
schreiben**. Nichts hindert euch daran, Unsinn wie
`schwein1.gewicht = -50` zu schreiben – ein negatives Gewicht ergibt
keinen Sinn, aber Python würde es klaglos akzeptieren.

### 2. Konvention: "privates" Attribut mit Unterstrich

Python kennt kein echtes `private` wie z. B. Java. Per **Konvention**
markiert man ein Attribut, auf das man nicht direkt von außen zugreifen
soll, mit einem führenden Unterstrich:

```python
class Schwein:
    def __init__(self, name, gewicht):
        self.name = name
        self._gewicht = gewicht   # "privat" per Konvention
```

Das ist kein technischer Schutz, sondern ein Signal an andere
Entwickler: "Finger weg, nutzt stattdessen die dafür vorgesehenen
Methoden."

### 3. Getter – kontrolliertes Lesen

Eine Getter-Methode gibt den Wert des Attributs zurück:

```python
    def gewicht_holen(self):
        return self._gewicht
```

### 4. Setter – kontrolliertes Schreiben mit Prüfung

Eine Setter-Methode setzt das Attribut nur, wenn der neue Wert gültig
ist – sonst löst sie (wie in Block 14 gelernt) einen Fehler aus:

```python
    def gewicht_setzen(self, neues_gewicht):
        if neues_gewicht < 0:
            raise ValueError("Gewicht darf nicht negativ sein")
        self._gewicht = neues_gewicht
```

Damit ist sichergestellt: Wer auch immer das Gewicht ändern will, muss
über `gewicht_setzen()` gehen – und ein negativer Wert wird dort
zuverlässig abgefangen, egal von welcher Stelle im Programm aus die
Methode aufgerufen wird.

## Pflichtteil

1. Passt die Klasse `Schwein` an: Das Gewicht wird intern als
   `self._gewicht` gespeichert (weiterhin ohne Vorbelegung im
   Konstruktor).
2. Schreibt eine Getter-Methode `gewicht_holen(self)`, die
   `self._gewicht` zurückgibt.
3. Schreibt eine Getter-Methode `name_holen(self)`, die `self.name`
   zurückgibt (auch `name` bekommt jetzt einen Getter, auch wenn ihr
   dafür keinen Setter braucht).
4. Schreibt eine Setter-Methode `gewicht_setzen(self, neues_gewicht)`
   wie im Beispiel oben (mit Prüfung auf negative Werte).
5. Passt `fuettern(self)` so an, dass es intern
   `self.gewicht_setzen(self.gewicht_holen() + 1)` aufruft, statt
   `self._gewicht` direkt zu verändern – so läuft jede Änderung über
   dieselbe geprüfte Stelle.
6. Erstellt ein `Schwein`-Objekt. Gebt das Gewicht über den Getter aus,
   setzt es über den Setter auf einen neuen (gültigen) Wert und gebt es
   erneut aus.
7. Versucht testweise, das Gewicht über den Setter auf einen negativen
   Wert zu setzen. Fangt den `ValueError` mit `try`/`except` ab und
   gebt eine passende Meldung aus.

## Erwartete Ausgabe (Beispiel)

```
Bello 50
Bello 70
Bello 71
Ungültig: Gewicht darf nicht negativ sein
```

## Erweiterung

Python bietet für genau dieses Muster eine elegantere,
"pythonischere" Schreibweise: `@property` und `@<attribut>.setter`.
Damit könnt ihr weiterhin ganz normal `schwein.gewicht` lesen (und ggf.
schreiben) – im Hintergrund laufen aber trotzdem Getter bzw. Setter mit
eurer Prüfung.

Baut die Klasse `SchweinProperty` mit **beiden** Attributen als
Property, aber mit unterschiedlichem Verhalten:

- `name` bekommt **Getter und Setter** – der Setter lehnt den Namen
  `"Elsa"` ab (`raise ValueError`).
- `gewicht` bekommt **nur einen Getter, keinen Setter** – es ist damit
  **read-only** von außen. Ein Versuch, `schwein.gewicht = 70` zu
  schreiben, löst automatisch einen `AttributeError` aus (Python
  merkt: "für dieses Attribut gibt es keinen Setter").

```python
class SchweinProperty:
    def __init__(self, name, gewicht):
        self.name = name        # ruft den Setter auf -> wird geprueft
        self._gewicht = gewicht  # kein Setter fuer gewicht -> direkt setzen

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
        return self._gewicht   # kein @gewicht.setter -> read-only

    def fuettern(self):
        self._gewicht += 1   # innerhalb der Klasse darf man _gewicht direkt aendern
```

Aufgaben dazu:

1. Erzeugt ein Objekt, gebt `name` und `gewicht` aus.
2. Versucht testweise `schwein.name = "Elsa"`, fangt den `ValueError`
   ab.
3. Versucht testweise `schwein.gewicht = 70`, fangt den
   `AttributeError` ab (ein **anderer** Fehlertyp als bei `name`!).
4. Ruft `schwein.fuettern()` auf und gebt `schwein.gewicht` erneut aus
   – das funktioniert, weil `fuettern()` **innerhalb** der Klasse
   direkt auf `self._gewicht` zugreift, nicht über die (read-only)
   Property.
5. **Was passiert, wenn man `_gewicht` von außen aufruft?** Gebt
   `schwein._gewicht` direkt aus (funktioniert – Python verhindert das
   nicht!) und weist ihm testweise sogar einen neuen Wert zu, z. B.
   `schwein._gewicht = 999`. Gebt danach `schwein.gewicht` erneut aus.

   Das zeigt den entscheidenden Punkt: Der führende Unterstrich ist
   **nur eine Konvention**, kein echter Schutz. Die read-only-Property
   verhindert lediglich `schwein.gewicht = ...` (den Weg über den
   fehlenden Setter) – wer stattdessen direkt `schwein._gewicht`
   anspricht, kommt problemlos vorbei und kann den Wert ändern, ganz
   ohne eure Prüfung. "Read-only" in Python ist also immer nur so
   sicher wie die Disziplin, die eingebaute Schnittstelle (`.gewicht`)
   zu benutzen statt `._gewicht` direkt anzufassen.

Erwartete Ausgabe dazu (Beispiel):

```
Bello 50
Ungültig: Name darf nicht 'Elsa' sein
Ungültig: property 'gewicht' of 'SchweinProperty' object has no setter
51
51
999
```
