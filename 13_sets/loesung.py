"""Block 13 - Sets."""

farben_liste = ["rot", "blau", "rot", "grün", "blau"]
farben_set = set(farben_liste)
print(farben_set)

print("'grün' enthalten:", "grün" in farben_set)

gruppe_a = {"Anna", "Ben", "Clara"}
gruppe_b = {"Clara", "David", "Anna"}

print(gruppe_a | gruppe_b)
print(gruppe_a & gruppe_b)
print(gruppe_a - gruppe_b)

gruppe_a.add("Emma")
print(gruppe_a)
