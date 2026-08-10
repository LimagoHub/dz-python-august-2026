""""Block 17b - Erweiterung: @property, name geprueft, gewicht read-only."""


class SchweinProperty:
    def __init__(self, name, gewicht):
        self.name = name         # ruft den Setter auf -> wird geprueft
        self._gewicht = gewicht  # kein Setter fuer gewicht -> direkt setzen

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, neuer_name):
        if neuer_name == "Elsa":
            raise ValueError("Name darf nicht 'Elsa' sein")
        self._name = neuer_name

    @property
    def gewicht(self):
        return self._gewicht   # kein @gewicht.setter -> read-only

    def fuettern(self):
        self._gewicht += 1   # innerhalb der Klasse darf man _gewicht direkt aendern


schwein = SchweinProperty("Bello", 50)
print(schwein.name, schwein.gewicht)

try:
    schwein.name = "Elsa"
except ValueError as fehler:
    print("Ungültig:", fehler)

try:
    schwein.gewicht = 70
except AttributeError as fehler:
    print("Ungültig:", fehler)

schwein.fuettern()
print(schwein.gewicht)

# Was passiert, wenn man _gewicht direkt aufruft?
print(schwein._gewicht)      # funktioniert - kein echter Schutz in Python!
schwein._gewicht = 999       # umgeht die read-only-Property komplett
print(schwein.gewicht)       # zeigt jetzt 999 - die Pruefung wurde nie ausgefuehrt
