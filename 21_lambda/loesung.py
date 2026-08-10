"""Block 21 - Lambda-Funktionen."""

quadrat = lambda x: x ** 2
print(quadrat(5))

personen = [("Anna", 23), ("Ben", 19), ("Clara", 31)]
nach_alter = sorted(personen, key=lambda person: person[1])
print(nach_alter)

zahlen = [3, 8, 12, 5, 20]
quadrate_map = list(map(lambda x: x ** 2, zahlen))
print(quadrate_map)

gerade = list(filter(lambda x: x % 2 == 0, zahlen))
print(gerade)

quadrate_comprehension = [x ** 2 for x in zahlen]
print(quadrate_map == quadrate_comprehension)
