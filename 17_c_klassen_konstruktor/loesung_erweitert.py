"""Block 17c - Erweiterung: Konstruktor mit benanntem Argument aufrufen."""


class Schwein:
    def __init__(self, name="Nobody", gewicht=10):
        self.name = name
        self.gewicht = gewicht

    def fuettern(self):
        self.gewicht += 1


schwein4 = Schwein(gewicht=99)
print(schwein4.name, schwein4.gewicht)

# Schwein(99) wuerde NICHT dasselbe Ergebnis liefern: Ohne den Schluesselnamen
# "gewicht=" wird 99 rein positional dem ERSTEN Parameter (name) zugewiesen.
# Es entstuende also ein Schwein mit name=99 (int statt str!) und
# gewicht=10 (Default) - genau verkehrt herum.
