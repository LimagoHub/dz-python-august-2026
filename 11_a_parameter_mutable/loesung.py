"""Block 11a - Container als Funktionsparameter: mutable/immutable."""


def verdopple_versuch(zahl):
    zahl = zahl * 2
    print("innen:", zahl)


n = 5
verdopple_versuch(n)
print("außen:", n)


def fuege_hinzu(liste, element):
    liste.append(element)


einkaufsliste = ["Milch"]
fuege_hinzu(einkaufsliste, "Brot")
print(einkaufsliste)


def ersetze_liste(liste):
    liste = ["Neu", "Anders"]
    print("innen:", liste)


ersetze_liste(einkaufsliste)
print("außen:", einkaufsliste)


def aktualisiere_preis(preise, artikel, neuer_preis):
    preise[artikel] = neuer_preis


preise = {"Apfel": 0.50, "Brot": 2.20}
aktualisiere_preis(preise, "Milch", 1.10)
print(preise)


def erstelle_auto(daten):
    marke = daten.get("marke", "unbekannt")
    farbe = daten.get("farbe", "weiß")
    ps = daten.get("ps", 100)
    print(f"{marke} in {farbe} mit {ps} PS")


erstelle_auto({"marke": "VW"})
erstelle_auto({"marke": "Audi", "farbe": "rot"})
erstelle_auto({"marke": "BMW", "farbe": "blau", "ps": 250})
