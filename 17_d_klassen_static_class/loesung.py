"""Block 17d - Klassen & Objekte (Teil 4: @staticmethod und @classmethod)."""


class Schwein:
    _anzahl_schweine = 0

    def __init__(self, name="Nobody", gewicht=10):
        self.name = name
        self.gewicht = gewicht
        Schwein._anzahl_schweine += 1

    def __del__(self):
        Schwein._anzahl_schweine -= 1

    def fuettern(self):
        self.gewicht += 1

    @classmethod
    def anzahl(cls):
        return cls._anzahl_schweine

    @staticmethod
    def ist_realistisches_gewicht(gewicht):
        return 1 <= gewicht <= 500


schwein1 = Schwein("Bello", 50)
schwein2 = Schwein("Emma", 42)
schwein3 = Schwein("David", 60)

print(Schwein.anzahl())
print(schwein1.anzahl())

print(Schwein.ist_realistisches_gewicht(300))
print(schwein1.ist_realistisches_gewicht(9000))
