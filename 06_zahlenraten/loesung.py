"""Block 6 - Zahlenraten: Uebersetzung von Zahlenraten.java nach Python."""

zufallszahl = 623

while True:
    print("Bitte geben Sie eine Zahl zwischen 1 und 1000 ein.")
    versuch = int(input())

    if versuch < zufallszahl:
        print("Ihre Zahl ist zu klein")

    if versuch > zufallszahl:
        print("Ihre Zahl ist zu groß")

    if versuch == zufallszahl:
        break

print("Sie haben die Zahl geraten")
