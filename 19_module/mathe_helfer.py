"""Block 19 - Modul mathe_helfer (von den Teilnehmern zu vervollstaendigen)."""


def quadrat(zahl):
    return zahl ** 2


def ist_gerade(zahl):
    return zahl % 2 == 0


def durchschnitt(zahlen):
    return sum(zahlen) / len(zahlen)


if __name__ == "__main__":
    print("Testlauf von mathe_helfer.py:")
    print(quadrat(4))
    print(ist_gerade(7))
    print(durchschnitt([1, 2, 3]))
