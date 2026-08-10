"""Block 9 - Scopes, Verdecken von Variablen, global und nonlocal."""


def zeige_lokal():
    lokal = "Ich bin lokal"
    print(lokal)


zeige_lokal()
# print(lokal)  # NameError: name 'lokal' is not defined -> zum Testen
#                 einmal einkommentieren, Fehler beobachten, dann wieder
#                 auskommentieren.


punktestand = 0


def punktestand_lokal_erhoehen():
    punktestand = 100  # neue LOKALE Variable, verdeckt die globale
    print("innen (lokal):", punktestand)


print("Vorher (global, unveraendert durch Shadowing):", punktestand)
punktestand_lokal_erhoehen()
print("Nachher (global, unveraendert durch Shadowing):", punktestand)


def punktestand_global_erhoehen(punkte):
    global punktestand
    punktestand += punkte


punktestand_global_erhoehen(5)
print("Nach global_erhoehen(5):", punktestand)

punktestand_global_erhoehen(3)
print("Nach global_erhoehen(3):", punktestand)


def erstelle_zaehler():
    stand = 0

    def zaehle():
        nonlocal stand
        stand += 1
        return stand

    return zaehle


zaehler = erstelle_zaehler()
print(zaehler())
print(zaehler())
print(zaehler())
