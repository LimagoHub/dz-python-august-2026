class Quadrat:
    __slots__ = ("_seitenlaenge")
    def __init__(self, seitenlaenge=0):
        self.seitenlaenge = seitenlaenge

    @property
    def seitenlaenge(self):
        return self._seitenlaenge

    @seitenlaenge.setter
    def seitenlaenge(self, value):
        if value < 0:
            raise ValueError(f"seitenlaenge darf nicht kleiner als 0 sein, war {value}")
        self._seitenlaenge = value

    @property
    def umfang(self):
        return 4 * self._seitenlaenge

    @umfang.setter
    def umfang(self, value):
        self.seitenlaenge = value / 4

    @property
    def flaeche(self):
        return self._seitenlaenge ** 2

    @flaeche.setter
    def flaeche(self, value):
        self.seitenlaenge = value ** 0.5

    def __str__(self):
        return f"Quadrat(seitenlaenge={self.seitenlaenge}, umfang={self.umfang}, flaeche={self.flaeche})"

