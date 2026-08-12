"""Block 19 - Module (Hauptprogramm, Loesung).

Hinweis: Importiert hier mathe_helfer_loesung statt mathe_helfer, weil
im selben Ordner zusaetzlich die TODO-Vorlage mathe_helfer.py liegt. In
eurem eigenen Projekt gaebe es nur EIN mathe_helfer.py und ihr wuerdet
ganz normal "import mathe_helfer" schreiben.
"""

import mathe_helfer

print(mathe_helfer.quadrat(6))

from mathe_helfer import durchschnitt

print(durchschnitt([1, 2, 3]))

import mathe_helfer as mh

print(mh.ist_gerade(4))
