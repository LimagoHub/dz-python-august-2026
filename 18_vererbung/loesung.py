"""Block 18 - Vererbung."""


class Tier:
    def __init__(self, name, gewicht):
        self.name = name
        self.gewicht = gewicht

    def fuettern(self):
        self.gewicht += 1

    def laut(self):
        return "..."


class Schwein(Tier):
    def __init__(self, name, gewicht, rasse):
        super().__init__(name, gewicht)
        self.rasse = rasse

    def laut(self):
        return "Oink!"


class Kuh(Tier):
    def laut(self):
        return "Muh!"


schwein1 = Schwein("Bello", 50, "Hausschwein")
kuh1 = Kuh("Elsa", 40)

print(schwein1.name, schwein1.gewicht, schwein1.laut())
print(kuh1.name, kuh1.gewicht, kuh1.laut())

print(isinstance(schwein1, Schwein))
print(isinstance(schwein1, Tier))
print(isinstance(schwein1, Kuh))
