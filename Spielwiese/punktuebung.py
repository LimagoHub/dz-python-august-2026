class Punkt:

    MAX = 10.0
    MIN = -10.0
    __slots__ = ("_x", "_y")

    def __init__(self, x=0.0, y=0.0):
        self.x = x
        self.y = y

    @property
    def x(self):
        return self._x

    @x.setter
    def x(self, value):
        if value < self.MIN or value > self.MAX:
            raise ValueError(f"x muss zwischen {self.MIN} und {self.MAX} liegen, war {value}")
        self._x = value

    @property
    def y(self):
        return self._y

    @y.setter
    def y(self, value):
        if value < self.MIN or value > self.MAX:
            raise ValueError(f"y muss zwischen {self.MIN} und {self.MAX} liegen, war {value}")
        self._y = value

    def rechts(self):
        self.x = self.x + 1

    def links(self):
        self.x = self.x - 1

    def oben(self):
        self.y = self.y + 1

    def unten(self):
        self.y = self.y - 1

    def __str__(self):
        return f"Punkt({self._x}, {self._y})"
