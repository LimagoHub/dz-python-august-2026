"""Block 16 - List Comprehensions."""

quadrate_schleife = []
for zahl in range(1, 6):
    quadrate_schleife.append(zahl ** 2)
print(quadrate_schleife)

quadrate_comprehension = [zahl ** 2 for zahl in range(1, 6)]
print(quadrate_comprehension)

zahlen = [3, 8, 12, 5, 20, 7, 14]
gerade = [zahl for zahl in zahlen if zahl % 2 == 0]
print(gerade)

woerter = ["Python", "ist", "cool"]
laengen = [len(wort) for wort in woerter]
print(laengen)

zahlen = [3, 8, 12, 5, 20]
kategorien = ["gerade" if zahl % 2 == 0 else "ungerade" for zahl in zahlen]
print(kategorien)

namen = ["Anna", "Ben", "Clara"]
namenslaengen = {name: len(name) for name in namen}
print(namenslaengen)
