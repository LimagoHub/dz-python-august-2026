"""Block 11 - Dictionaries."""

person = {"name": "Anna", "alter": 23, "stadt": "Hamburg"}

print(person["name"])
print(person.get("name"))
print(person.get("beruf", "unbekannt"))

person["beruf"] = "Entwicklerin"
person["alter"] = 24

for schluessel, wert in person.items():
    print(f"{schluessel}: {wert}")

print("'stadt' vorhanden:", "stadt" in person)
