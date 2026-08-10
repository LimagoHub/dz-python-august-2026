"""Block 20 - Generatoren (yield)."""


def gerade_zahlen_bis(n):
    for zahl in range(2, n + 1, 2):
        yield zahl


for zahl in gerade_zahlen_bis(6):
    print(zahl)

gen = gerade_zahlen_bis(6)
print(next(gen))
print(next(gen))
print(next(gen))

try:
    next(gen)
except StopIteration:
    print("Generator ist erschöpft.")

quadrate_gen = (zahl ** 2 for zahl in range(1, 11))
print(sum(quadrate_gen))

print(list(gerade_zahlen_bis(10)))
