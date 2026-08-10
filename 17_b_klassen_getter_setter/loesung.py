"""Block 17b - Klassen & Objekte (Teil 2: Getter und Setter)."""


class Schwein:
    def __init__(self, name, gewicht):
        self.name = name
        self._gewicht = gewicht

    def gewicht_holen(self):
        return self._gewicht

    def name_holen(self):
        return self.name

    def gewicht_setzen(self, neues_gewicht):
        if neues_gewicht < 0:
            raise ValueError("Gewicht darf nicht negativ sein")
        self._gewicht = neues_gewicht

    def fuettern(self):
        self.gewicht_setzen(self.gewicht_holen() + 1)


schwein1 = Schwein("Bello", 50)
print(schwein1.name_holen(), schwein1.gewicht_holen())

schwein1.gewicht_setzen(70)
print(schwein1.name_holen(), schwein1.gewicht_holen())

schwein1.fuettern()
print(schwein1.name_holen(), schwein1.gewicht_holen())

try:
    schwein1.gewicht_setzen(-5)
except ValueError as fehler:
    print("Ungültig:", fehler)
