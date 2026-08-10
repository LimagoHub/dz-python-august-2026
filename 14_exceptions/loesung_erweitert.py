"""Block 14 - Exceptions, Erweiterung: try/except/else/finally kombiniert."""


def sichere_division(a, b):
    try:
        ergebnis = a / b
    except ZeroDivisionError:
        print("Division durch 0 ist nicht erlaubt.")
        ergebnis = None
    else:
        print("Ergebnis:", ergebnis)
    finally:
        print("Berechnung abgeschlossen")
    return ergebnis


sichere_division(10, 2)
sichere_division(10, 0)
