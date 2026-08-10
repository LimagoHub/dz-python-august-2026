"""Block 2a - Variablen genauer betrachtet, Erweiterung: is vs. ==."""

a = [1, 2, 3]
b = [1, 2, 3]

print("a == b:", a == b)  # True: gleicher Inhalt
print("a is b:", a is b)  # False: zwei verschiedene Objekte im Speicher

# a und b haben zufaellig den gleichen Inhalt, sind aber zwei eigenstaendige
# Listen-Objekte an unterschiedlichen Stellen im Speicher. "==" vergleicht
# den Inhalt (Wert), "is" vergleicht die Identitaet (id).
