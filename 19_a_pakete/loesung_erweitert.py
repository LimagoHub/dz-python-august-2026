"""Block 19a - Erweiterung: __init__.py laeuft nur beim ersten Import."""

from tierwelt.saeugetiere.schwein import Schwein
from tierwelt.saeugetiere import Kuh
from tierwelt.voegel.huhn import Huhn

schwein1 = Schwein("Bello", 50)
kuh1 = Kuh("Elsa", 40)
huhn1 = Huhn("Henriette", 2)

print(schwein1.name, schwein1.laut())
print(kuh1.name, kuh1.laut())
print(huhn1.name, huhn1.laut())

print("--- erneuter Import ---")
import tierwelt
import tierwelt.saeugetiere
# Keine der print()-Zeilen aus den __init__.py-Dateien laeuft hier noch
# einmal - Python haelt bereits geladene Pakete in sys.modules vor.
print("kein erneutes Laden sichtbar")
