"""Block 17 - Klassen & Objekte (Teil 1: eine einfache Klasse)."""


class Schwein:
    def __init__(self, name, gewicht):
        self.name = name
        self.gewicht = gewicht

    def fuettern(self):
        self.gewicht += 1


schwein1 = Schwein("Bello", 50)
schwein2 = Schwein("Emma", 42)

print(schwein1.name, schwein1.gewicht)
print(schwein2.name, schwein2.gewicht)

schwein1.fuettern()
schwein1.fuettern()
schwein1.fuettern()

print(schwein1.name, schwein1.gewicht)
print(schwein2.name, schwein2.gewicht)
