"""Block 18 - Erweiterung: info() als polymorphe Methode."""


class Tier:
    def __init__(self, name, gewicht):
        self.name = name
        self.gewicht = gewicht

    def fuettern(self):
        self.gewicht += 1

    def laut(self):
        return "..."

    def info(self):
        return f"{self.name} ({self.gewicht} kg) sagt {self.laut()}"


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

print(schwein1.info())
print(kuh1.info())
