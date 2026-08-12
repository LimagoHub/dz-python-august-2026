from ..PersonClass import Person
class NatuerlichePersonen(Person):
    __slots__ = ("_vorname", "_nachname")
    def __init__(self,personid, vorname = "John", nachname="Doe"):
        super().__init__(personid)
        self._vorname = vorname
        self._nachname = nachname

    @property
    def art(self):
        return "natürliche Person"

    @property
    def vorname(self):
        return self._vorname

    @property
    def nachname(self):
        return self._nachname

    @nachname.setter
    def nachname(self,nachname):
        self._nachname = nachname

    @vorname.setter
    def vorname(self,vorname):
        self._vorname = vorname

    def __str__(self):
        return f"NatuerlichePerson: art={self.art}, personid={self.personid}, vorname={self.vorname}, nachname={self.nachname}"
