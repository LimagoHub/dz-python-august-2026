"""Block 3 - Operatoren & Ausdruecke, Erweiterung: Eingabe per input()."""

a = int(input("Gib a ein: "))
b = int(input("Gib b ein: "))

print("Summe:", a + b)
print("Differenz:", a - b)
print("Produkt:", a * b)
print("Division:", a / b)
print("Ganzzahldivision:", a // b)
print("Rest:", a % b)
print("Potenz:", a ** b)

print("a == b:", a == b)
print("a != b:", a != b)
print("a < b:", a < b)
print("a > b:", a > b)
print("a <= b:", a <= b)
print("a >= b:", a >= b)

vorname = "Anna"
nachname = "Meier"

print("Voller Name:", vorname + " " + nachname)
print(f"Voller Name: {vorname} {nachname}")
