class Punkt:

    MAX = 10.0
    MIN = -10.0
    __slots__ = ("_x", "_y")

    def __init__(self, x=0.0, y=0.0):
        self._set_x(x)
        self._set_y(y)

    @property
    def x(self):
        return self._x

    def _set_x(self, value):
        if value < self.MIN or value > self.MAX:
            raise ValueError(f"x muss zwischen {self.MIN} und {self.MAX} liegen, war {value}")
        self._x = value

    @property
    def y(self):
        return self._y

    def _set_y(self, value):
        if value < self.MIN or value > self.MAX:
            raise ValueError(f"y muss zwischen {self.MIN} und {self.MAX} liegen, war {value}")
        self._y = value

    def __str__(self):
        return f"Punkt({self._x}, {self._y})"

    def rechts(self):
        self._set_x(self.x + 1)

    def links(self):
        self._set_y(self.y + 1)

    def oben(self):
        self._set_y(self.y + 1)

    def unten(self):
        self._set_y(self.y - 1)



p1 = Punkt()

for i in range(12):
    p1.rechts()
    print(p1)
