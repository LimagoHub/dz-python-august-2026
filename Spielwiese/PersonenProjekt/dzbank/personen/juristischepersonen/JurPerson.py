from ..PersonClass import Person


class JuristischePerson(Person):
    __slots__ = ("_firma",)
    def __init__(self, id,firma):
        super().__init__(id)
        self.firma = firma

    @property
    def art(self):
        return "juristische Person"

    @property
    def firma(self):
        return self._firma

    @firma.setter
    def firma(self, firma):
        self._firma = firma

    def __str__(self):
        return f"JuristischePerson: art={self.art}, personid={self.personid}, firma={self.firma}"

