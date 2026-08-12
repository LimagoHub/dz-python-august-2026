"""Block 6 - Zahlenraten: Uebersetzung von Zahlenraten.java nach Python."""
def sichere_zahl_eingabe(prompt):
    while True:
        eingabe = input(prompt)
        try:
            return int(eingabe)
        except ValueError:
            print("Das war keine gültige Zahl. Bitte erneut versuchen.")


zufallszahl = 623

while True:


    versuch = sichere_zahl_eingabe("Bitte geben Sie eine Zahl zwischen 1 und 1000 ein.")

    if versuch < zufallszahl:
        print("Ihre Zahl ist zu klein")

    if versuch > zufallszahl:
        print("Ihre Zahl ist zu groß")

    if versuch == zufallszahl:
        break

print("Sie haben die Zahl geraten")
