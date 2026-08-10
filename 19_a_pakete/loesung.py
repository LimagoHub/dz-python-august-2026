"""Block 19a - Pakete (Hauptprogramm, Loesung)."""

from tierwelt.saeugetiere.schwein import Schwein
from tierwelt.saeugetiere import Kuh
from tierwelt.voegel.huhn import Huhn

schwein1 = Schwein("Bello", 50)
kuh1 = Kuh("Elsa", 40)
huhn1 = Huhn("Henriette", 2)

print(schwein1.name, schwein1.laut())
print(kuh1.name, kuh1.laut())
print(huhn1.name, huhn1.laut())
