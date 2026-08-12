from abc import ABC, abstractmethod

class Person(ABC):
    __slots__ = ("_personid",)
    def __init__(self, personid = "unbekannt"):
        self.personid = personid

    @property
    @abstractmethod
    def art(self):
        pass

    @property
    def personid(self):
        return self._personid

    @personid.setter
    def personid(self, personid):
        self._personid = personid