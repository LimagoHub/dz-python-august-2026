"""Block 9 - Scopes, Erweiterung: zwei unabhaengige Zaehler."""


def erstelle_zaehler():
    stand = 0

    def zaehle():
        nonlocal stand
        stand += 1
        return stand

    return zaehle


zaehler_a = erstelle_zaehler()
zaehler_b = erstelle_zaehler()

print("a:", zaehler_a())  # a: 1
print("a:", zaehler_a())  # a: 2
print("b:", zaehler_b())  # b: 1  - eigener Stand, unabhaengig von a!
print("a:", zaehler_a())  # a: 3
print("b:", zaehler_b())  # b: 2
