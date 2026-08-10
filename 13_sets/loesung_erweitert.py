"""Block 13 - Sets, Erweiterung: Duplikate erkennen."""


def hat_duplikate(liste):
    return len(liste) != len(set(liste))


print(hat_duplikate([1, 2, 3]))
print(hat_duplikate([1, 2, 2, 3]))
