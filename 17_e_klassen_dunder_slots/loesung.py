"""Block 17e - Klassen & Objekte (Teil 5: Dunder-Methoden und __slots__)."""


class Schwein:
    def __init__(self, name="Nobody", gewicht=10):
        self.name = name
        self.gewicht = gewicht

    def fuettern(self):
        self.gewicht += 1

    def __str__(self):
        return f"Schwein {self.name} ({self.gewicht} kg)"

    def __repr__(self):
        return f"Schwein(name={self.name!r}, gewicht={self.gewicht!r})"

    def __eq__(self, other):
        return self.name == other.name and self.gewicht == other.gewicht

    def __len__(self):
        return self.gewicht

    def __del__(self):
        print(f"{self.name} wird entfernt")


schwein1 = Schwein("Bello", 50)
print(schwein1)
print(repr(schwein1))

schwein_a = Schwein("Emma", 42)
schwein_b = Schwein("Emma", 42)
print(schwein_a == schwein_b)

print(len(schwein1))

temp = Schwein()
del temp
