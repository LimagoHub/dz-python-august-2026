# Block 2a – Variablen genauer betrachtet: id, Wert und Typ

## Ziel

Ihr versteht, dass eine Variable in Python kein Behälter ist, sondern ein
**Name**, der auf ein **Objekt** verweist. Jedes Objekt besitzt eine
Identität (`id`), einen Wert und einen Typ. Ihr lernt, wie man diese
Informationen mit `id()`, `type()` und `is` abfragt.

## Ausgangslage

Ihr habt Block 2 (Variablen & Datentypen) abgeschlossen und wisst, wie
man Variablen mit unterschiedlichen Datentypen anlegt. Ihr habt die
Datei `vorlage.py` aus diesem Ordner.

## Hintergrund: Was ist eine Variable wirklich?

In Python ist eine Variable ein **Name**, der an ein **Objekt** gebunden
ist. Das Objekt selbst besitzt:

- **Wert** – die eigentlichen Daten, z. B. `42`
- **Typ** – die Art des Objekts, z. B. `int` – abfragbar mit `type(x)`
- **Identität (id)** – eine eindeutige Kennung, die das Objekt während
  seiner Lebenszeit identifiziert – abfragbar mit `id(x)` (in CPython
  praktisch die Speicheradresse)

Weist ihr eine Variable einer anderen zu (`y = x`), zeigen zunächst
**beide Namen auf dasselbe Objekt** – `id(x) == id(y)`. Weist ihr `y`
danach einen *neuen* Wert zu, bekommt `y` ein **neues** Objekt; `x`
bleibt unverändert auf das alte Objekt zeigen.

![Eine Variable als Name, der auf ein Objekt mit Wert, Typ und id zeigt](variable_objekt.svg)

## Pflichtteil

1. Legt eine Variable `x = 42` an und gebt Wert, `type(x)` und `id(x)`
   aus.
2. Legt `y = x` an und vergleicht `id(x)` mit `id(y)` sowie das Ergebnis
   von `x is y`.
3. Weist `y = 99` zu (neuer Wert) und gebt erneut `id(x)`, `id(y)` sowie
   `x is y` aus. Was hat sich geändert, was nicht?
4. Wiederholt Schritt 1 für mindestens drei weitere Werte
   unterschiedlichen Typs (z. B. `float`, `str`, `bool`) und gebt jeweils
   Wert, Typ und id aus.

## Erwartete Ausgabe (Beispiel)

```
x = 42 , Typ: <class 'int'> , id: 140712834760128
y = x  -> id(y): 140712834760128 , x is y: True
y = 99 -> id(x): 140712834760128 , id(y): 140712834760800 , x is y: False
```

(Die konkreten id-Werte unterscheiden sich bei euch und von Lauf zu
Lauf.)

## Erweiterung

Findet mit `is` und `==` heraus, worin sich beide Vergleichsoperatoren
unterscheiden: Legt zwei *unabhängig* erzeugte, aber inhaltlich gleiche
Listen an (`a = [1, 2, 3]`, `b = [1, 2, 3]`) und vergleicht `a == b`
sowie `a is b`. Erklärt in einem Kommentar, warum die Ergebnisse
unterschiedlich ausfallen.
