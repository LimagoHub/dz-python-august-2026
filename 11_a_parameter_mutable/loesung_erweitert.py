"""Block 11a - Erweiterung: **kwargs statt explizitem dict-Parameter."""


def erstelle_auto_kwargs(**daten):
    marke = daten.get("marke", "unbekannt")
    farbe = daten.get("farbe", "weiß")
    ps = daten.get("ps", 100)
    print(f"{marke} in {farbe} mit {ps} PS")


erstelle_auto_kwargs(marke="VW")
erstelle_auto_kwargs(marke="Audi", farbe="rot")
erstelle_auto_kwargs(marke="BMW", farbe="blau", ps=250)

# Unterschied zum expliziten dict-Parameter: hier werden die Werte als
# einzelne Schluessel=Wert-Argumente uebergeben (kein {}-Dict-Literal
# noetig), Python sammelt sie automatisch in "daten".
