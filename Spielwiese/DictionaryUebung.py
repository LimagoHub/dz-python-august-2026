# Merkur, Venus, Erde, Mars, Jupiter, Saturn, Uranus, Neptun, Pluto (Durchmesser in km)

masse = [3.301e23, 4.867e24, 5.972e24, 6.417e23, 1.898e27, 5.683e26, 8.681e25, 1.024e26, 1.303e22]

planeten = {"Merkur":4879, "Venus":12104, "Erde":12756, "Mars":6792, "Jupiter":142984, "Saturn":120536, "Uranus":51118, "Neptun": 49528}

print(planeten["Erde"])

for planet, durchmesser in planeten.items():
    print(f"{planet} hat den durchmesser {durchmesser}")

print("Erde" in planeten)