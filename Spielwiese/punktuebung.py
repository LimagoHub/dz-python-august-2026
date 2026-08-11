class Punkt:

    MAX = 10.0
    MIN = -10.0
    __slots__ = ("x_", "y_")

    def __init__(self, x=0.0, y=0.0):
        self.x = x
        self.y = y

    @property
    def x(self):
        return self.x_

    @x.setter
    def x(self, value):
        if value < self.MIN or value > self.MAX:
            raise ValueError(f"x muss zwischen {self.MIN} und {self.MAX} liegen, war {value}")
        self.x_ = value

    @property
    def y(self):
        return self.y_

    @y.setter
    def y(self, value):
        if value < self.MIN or value > self.MAX:
            raise ValueError(f"y muss zwischen {self.MIN} und {self.MAX} liegen, war {value}")
        self.y_ = value

    def __str__(self):
        return f"Punkt({self.x_}, {self.y_})"

    def rechts(self):
        self.x += 1

    def links(self):
        self.y += 1

    def oben(self):
        self.y += 1

    def unten(self):
        self.y -= 1



p1 = Punkt()

for i in range(12):
    p1.rechts()
    print(p1)