"""Block 12 - Tupel, Erweiterung: Ein-Element-Tupel-Falle."""

x = (5)
y = (5,)

print(type(x))  # <class 'int'>  - keine Klammer macht kein Tupel
print(type(y))  # <class 'tuple'> - erst das Komma macht das Tupel
