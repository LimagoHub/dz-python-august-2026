"""Block 12 - Tupel."""

punkt = (3, 7)
print(punkt)
print(type(punkt))

# punkt[0] = 10  # TypeError: 'tuple' object does not support item assignment

x, y = punkt
print(x, y)


def min_max(zahlen):
    return min(zahlen), max(zahlen)


kleinstes, groesstes = min_max([4, 12, 7, 9])
print(kleinstes, groesstes)

a = 1
b = 2
a, b = b, a
print(a, b)

entfernungen = {(0, 0): 0, (3, 4): 5, (1, 1): 1.41}
print(entfernungen[(3, 4)])
