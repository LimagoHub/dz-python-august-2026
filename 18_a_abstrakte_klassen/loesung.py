"""Block 18a - Abstrakte Klassen und Interfaces."""

from abc import ABC, abstractmethod


class Fuetterbar(ABC):
    @abstractmethod
    def fuettern(self):
        pass


class LautGebend(ABC):
    @abstractmethod
    def laut(self):
        pass


class Tier(Fuetterbar, LautGebend):
    def __init__(self, name, gewicht):
        self.name = name
        self.gewicht = gewicht

    def fuettern(self):
        self.gewicht += 1
    # laut() wird bewusst NICHT implementiert -> Tier bleibt abstrakt


try:
    Tier("X", 1)
except TypeError as fehler:
    print("Ungültig:", fehler)


class Schwein(Tier):
    def laut(self):
        return "Oink!"


class Kuh(Tier):
    def laut(self):
        return "Muh!"


schwein1 = Schwein("Bello", 50)
print(schwein1.name, schwein1.gewicht, schwein1.laut())

print(isinstance(schwein1, Fuetterbar))
print(isinstance(schwein1, LautGebend))
