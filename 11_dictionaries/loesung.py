"""Block 11 - Dictionaries."""

person = {"name": "Anna", "alter": 23, "stadt": "Hamburg", "sprachen": ["deutsch", "english"]}

print(person["name"])
print(person.get("name"))
print(person.get("beruf", "unbekannt"))

person["beruf"] = "Entwicklerin"
person["alter"] = 24

for schluessel, wert in person.items():
    print(f"{schluessel}: {wert}")

print("'stadt' vorhanden:", "stadt" in person)

l1 = [10,20,30]
l2 = [40,50,60,70,80,90]

liste = [l1, l2]

print(liste[0][1])

Anna = {"name": "Anna", "alter": 23, "stadt": "Hamburg"}
Peter = {"name": "Peter", "alter": 23, "stadt": "Hamburg"}

liste = [Peter, Anna]

print(liste[0]["name"])
