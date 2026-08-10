"""Block 2 - Variablen & Datentypen, Erweiterung: Eingabe per input()."""

name = "Anna"
ist_student = True

alter = int(input("Wie alt bist du? "))
groesse_m = float(input("Wie groß bist du (in Metern)? "))

print(f"Name: {name}")
print(f"Alter: {alter}")
print(f"Größe: {groesse_m}")
print(f"Ist Student: {ist_student}")

print(type(name), type(alter), type(groesse_m), type(ist_student))
