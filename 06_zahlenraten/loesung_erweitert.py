"""Block 6 - Zahlenraten, Erweiterung: Anzahl der Versuche zaehlen."""

zufallszahl = 623
versuche = 0

while True:
    print("Bitte geben Sie eine Zahl zwischen 1 und 1000 ein.")
    versuch = int(input())
    versuche += 1

    if versuch < zufallszahl:
        print("Ihre Zahl ist zu klein")

    if versuch > zufallszahl:
        print("Ihre Zahl ist zu groß")

    if versuch == zufallszahl:
        break

print(f"Sie haben die Zahl in {versuche} Versuchen geraten")
