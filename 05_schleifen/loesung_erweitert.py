"""Block 5 - Schleifen, Erweiterung: Eingabe per input() + Schritte zaehlen."""

n = int(input("Gib eine Zahl ein: "))

schritte = 0
while n != 0:
    n = n // 2
    schritte += 1
    print(n)

print("Anzahl Halbierungen bis 0:", schritte)
