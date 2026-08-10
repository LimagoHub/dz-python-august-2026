"""Block 10 - Strings vertiefen, Erweiterung: Vokale zaehlen."""


def zaehle_vokale(wort):
    vokale = "aeiouAEIOU"
    anzahl = 0
    for buchstabe in wort:
        if buchstabe in vokale:
            anzahl += 1
    return anzahl


for wort in ("Python", "Programmieren", "xyz"):
    print(f"{wort}: {zaehle_vokale(wort)} Vokale")
