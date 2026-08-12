class Quadrat:
    __slots__ = ("_seitenlaenge")
    def __init__(self, seitenlaenge=0.0):# Konstruktor
        self.seitenlaenge = seitenlaenge

    @property # GET Property. liefert nur den Wert
    def seitenlaenge(self):
        return self._seitenlaenge


    @seitenlaenge.setter
    def seitenlaenge(self, seitenlaenge):
        if seitenlaenge < 0:
            raise ValueError("seitenlaenge must be ge than 0")
        self._seitenlaenge = float(seitenlaenge)

    @property
    def umfang(self):
        return 4.0 * self.seitenlaenge

    @umfang.setter
    def umfang(self, umfang):
        self.seitenlaenge = umfang / 4.0

    @property
    def flaeche(self):
        return self.seitenlaenge ** 2

    @flaeche.setter
    def flaeche(self, flaeche):
        if flaeche < 0:
            raise ValueError("flaeche must be greaterequal than 0")
        self.seitenlaenge = flaeche ** 0.5

    def __eq__(self, other):
        return self.seitenlaenge == other.seitenlaenge

    def __str__(self):
        return f"Quadrat: Seitenlaenge = {self.seitenlaenge} Umfang = {self.umfang} Flaeche = {self.flaeche}"



q1 = Quadrat(seitenlaenge=3) # q1 -> referenz auf das objekt
q2 = Quadrat(seitenlaenge=3)

print(q1 == q2)
print(id(q1) == id(q2))

print(q1)











