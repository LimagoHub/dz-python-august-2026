"""Block 16 - List Comprehensions, Erweiterung: Set Comprehension."""

satz = "der schnelle fuchs springt"
eindeutige_buchstaben = {buchstabe for buchstabe in satz if buchstabe != " "}
print(eindeutige_buchstaben)
