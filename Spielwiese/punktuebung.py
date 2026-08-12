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
        self._x = float(value)

    @property
    def y(self):
        return self._y

    @y.setter
    def y(self, value):
        if value < self.MIN or value > self.MAX:
            raise ValueError(f"y muss zwischen {self.MIN} und {self.MAX} liegen, war {value}")
        self._y = float(value)

    def __str__(self):
        return f"{type(self).__name__}({self._x}, {self._y})"

    def rechts(self, offset= 1):
        self.x += offset



    def links(self):
        self.y += 1

    def oben(self):
        self.y += 1


    def unten(self):
        self.y -= 1

class Kreis(Punkt):
    __slots__ = ("_x", "_y", "_radius")

    def __init__(self, x=0.0, y=0.0, radius=0.0):
        super().__init__(x,y)
        self._radius = radius
    def __str__(self):
        return f"{super().__str__()} Radius: {self._radius}"

# class Kreis: zusaetzlich radius, setRdaius getRadiud als Properties
# in Punkt die __eq__ ueberladen
# print (p1.x **2 + p1.y ** 2) ** 0.5
k1 = Kreis()
k2 = Kreis()




