"""Block 18 - Vererbung."""
from abc import ABC, abstractmethod

class Tier(ABC):
    def __init__(self, name, gewicht):
        self.name = name
        self.gewicht = gewicht

    def fuettern(self):
        self.gewicht += 1

    @abstractmethod
    def laut(self):
        pass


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

#t1 = Tier("Fritz", 10)
#print(t1.name, t1.gewicht, t1.laut())