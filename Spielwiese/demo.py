class Schwein:
    __slots__ = ("_name", "_gewicht")
    def __init__(self, name ="Nobody", gewicht = 10):
        self._name = name
        self._gewicht = gewicht
    def fuettern(self, anzahlKartoffeln = 1):
        self._set_gewicht(self.gewicht + anzahlKartoffeln)

    def __del__(self):
        print(f"Quuiiiiiek {self._name} RIP")

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, neuer_name):
        if neuer_name == "Elsa":
            raise ValueError("Name darf nicht 'Elsa' sein")
        self._name = neuer_name

    def _set_gewicht(self, gewicht):
        if gewicht < 10:
            raise ValueError("Gewicht darf nicht < 10 sein")
        self._gewicht = gewicht


    def __str__(self):
        return f"Schwein: Name: {self._name}, gewicht: {self._gewicht}"

    def __eq__(self, other):
        if isinstance(other, Schwein):
            return self._name == other._name and self._gewicht == other._gewicht
        return False
    def __lt__(self, other):
        if isinstance(other, Schwein):
            return self._gewicht < other._gewicht
        return False

    def __hash__(self):
        return (hash(self._name), hash(self.gewicht))

    @property
    def gewicht(self):
        return self._gewicht




s1 = Schwein("Piggy")


s2 = Schwein("Piggy",20)


print(s1 < s2)

print(hash("Hallo"))




