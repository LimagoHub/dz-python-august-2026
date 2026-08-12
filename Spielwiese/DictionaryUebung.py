# Merkur, Venus, Erde, Mars, Jupiter, Saturn, Uranus, Neptun, Pluto (Durchmesser in km)



planeten = {
    "Merkur":4879,
    "Venus":12104,
    "Erde":12756,
    "Mars":6792,
    "Jupiter":142984,
    "Saturn":120536,
    "Uranus":51118,
    "Neptun": 49528}

planeten = {
    "Merkur":{
        "Durchmesser": 4879,
        "Masse": 3.301e23
    },
    "Venus": {
        "Durchmesser": 12104,
        "Masse": 4.867e24
    },
    "Erde":{
        "Durchmesser": 12756,
        "Masse": 5.972e24
    },
    "Mars":{
        "Durchmesser": 6792,
        "Masse": 6.417e23
    },
    "Jupiter":{
        "Durchmesser": 142984,
        "Masse": 1.898e27
    },
    "Saturn":{
        "Durchmesser": 120536,
        "Masse": 5.683e26
    },
    "Uranus":{
        "Durchmesser": 51118,
        "Masse": 8.681e25
    },
    "Neptun": {
        "Durchmesser": 49528,
        "Masse": 1.024e26
    }
}

for planet, werte in planeten.items():
    print(planet, werte)



