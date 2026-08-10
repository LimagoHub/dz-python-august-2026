"""Block 18a - Erweiterung: drittes Interface nur fuer Schwein."""

from abc import ABC, abstractmethod


class Fuetterbar(ABC):
    @abstractmethod
    def fuettern(self):
        pass


class LautGebend(ABC):
    @abstractmethod
    def laut(self):
        pass


class Vergleichbar(ABC):
    @abstractmethod
    def ist_schwerer_als(self, andere):
        pass


class Tier(Fuetterbar, LautGebend):
    def __init__(self, name, gewicht):
        self.name = name
        self.gewicht = gewicht

    def fuettern(self):
        self.gewicht += 1


class Schwein(Tier, Vergleichbar):
    def laut(self):
        return "Oink!"

    def ist_schwerer_als(self, andere):
        return self.gewicht > andere.gewicht


class Kuh(Tier):
    def laut(self):
        return "Muh!"


schwein1 = Schwein("Bello", 50)
kuh1 = Kuh("Elsa", 40)

print(isinstance(schwein1, Vergleichbar))
print(isinstance(kuh1, Vergleichbar))
print(schwein1.ist_schwerer_als(kuh1))
