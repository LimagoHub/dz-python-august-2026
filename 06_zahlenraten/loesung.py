"""Block 6 - Zahlenraten: Uebersetzung von Zahlenraten.java nach Python."""

zufallszahl = 623

while True:

    versuch = int(input("Bitte geben Sie eine Zahl zwischen 1 und 1000 ein.\n"))

    if versuch < zufallszahl:
        print("Ihre Zahl ist zu klein")

    if versuch > zufallszahl:
        print("Ihre Zahl ist zu groß")

    if versuch == zufallszahl:
        break

print("Sie haben die Zahl geraten")
