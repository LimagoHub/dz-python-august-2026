"""Block 17d - Erweiterung: Shadowing-Falle bei Klassenattributen."""


class SchweinFalsch:
    anzahl_schweine = 0

    def __init__(self, name="Nobody", gewicht=10):
        self.name = name
        self.gewicht = gewicht
        self.anzahl_schweine += 1   # FALSCH: erzeugt eine neue Instanzvariable!


a = SchweinFalsch("Bello")
b = SchweinFalsch("Emma")
c = SchweinFalsch("David")

print(a.anzahl_schweine)
print(b.anzahl_schweine)
print(c.anzahl_schweine)

# Jedes Objekt zeigt 1 statt eines gemeinsamen Zaehlers (der eigentlich 3
# sein muesste). Grund: "self.anzahl_schweine += 1" liest beim ersten Mal
# noch das Klassenattribut (0), zaehlt 1 dazu (1) - die anschliessende
# ZUWEISUNG erzeugt aber eine neue, objekteigene Instanzvariable
# "anzahl_schweine", die das Klassenattribut fuer dieses eine Objekt
# verdeckt (Shadowing, siehe Block 9). Das Klassenattribut
# SchweinFalsch.anzahl_schweine bleibt dabei unveraendert bei 0.
print("Klassenattribut selbst:", SchweinFalsch.anzahl_schweine)
