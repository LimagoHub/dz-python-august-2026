"""Block 17c - Klassen & Objekte (Teil 3: Konstruktor "ueberladen")."""


class Schwein:
    def __init__(self, name="Nobody", gewicht=10):
        self.name = name
        self.gewicht = gewicht

    def fuettern(self):
        self.gewicht += 1


schwein1 = Schwein()
schwein2 = Schwein("Bello")
schwein3 = Schwein("Emma", 42)

print(schwein1.name, schwein1.gewicht)
print(schwein2.name, schwein2.gewicht)
print(schwein3.name, schwein3.gewicht)

schwein1.fuettern()
schwein1.fuettern()
print(schwein1.name, schwein1.gewicht)
