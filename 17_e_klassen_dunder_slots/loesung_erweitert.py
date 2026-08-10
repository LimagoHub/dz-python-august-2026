"""Block 17e - Erweiterung: __slots__ verhindert neue Attribute."""


class Schwein:
    __slots__ = ("name", "gewicht")

    def __init__(self, name="Nobody", gewicht=10):
        self.name = name
        self.gewicht = gewicht


schwein1 = Schwein("Bello", 50)

try:
    schwein1.farbe = "rosa"
except AttributeError as fehler:
    print("Ungültig:", fehler)
