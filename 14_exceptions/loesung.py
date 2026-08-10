"""Block 14 - Exceptions (try/except)."""


def sichere_zahl_eingabe():
    while True:
        eingabe = input("Bitte eine Zahl eingeben: ")
        try:
            return int(eingabe)
        except ValueError:
            print("Das war keine gültige Zahl. Bitte erneut versuchen.")


def teile(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Division durch 0 ist nicht erlaubt.")
        return None


def hole_element(liste, index):
    try:
        return liste[index]
    except IndexError:
        print("Index außerhalb der Liste.")
        return None


def pruefe_alter(alter):
    if alter < 0:
        raise ValueError("Alter darf nicht negativ sein")
    return alter


zahl = sichere_zahl_eingabe()
print("Gültige Zahl:", zahl)

print("Ergebnis:", teile(10, 0))

zahlen = [1, 2, 3]
print("Element:", hole_element(zahlen, 5))

print("Alter ok:", pruefe_alter(23))

try:
    pruefe_alter(-5)
except ValueError as fehler:
    print("Ungültig:", fehler)
