"""Block 11 - Dictionaries, Erweiterung: Notendurchschnitt."""

noten = {"Anna": [1, 2, 1], "Ben": [3, 2, 4]}


def durchschnitt(noten_liste):
    summe = 0
    for note in noten_liste:
        summe += note
    return summe / len(noten_liste)


for name, noten_liste in noten.items():
    print(f"{name}: {durchschnitt(noten_liste):.2f}")
