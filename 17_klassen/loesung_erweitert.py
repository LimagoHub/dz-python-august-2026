"""Block 17 - Klassen & Objekte, Erweiterung: Methode mit Rueckgabewert."""


class Schwein:
    def __init__(self, name, gewicht):
        self.name = name
        self.gewicht = gewicht

    def fuettern(self):
        self.gewicht += 1

    def info(self):
        return f"{self.name} wiegt {self.gewicht} kg"


schwein1 = Schwein("Bello", 50)
schwein2 = Schwein("Emma", 42)

schwein1.fuettern()
schwein1.fuettern()
schwein1.fuettern()

print(schwein1.info())
print(schwein2.info())
