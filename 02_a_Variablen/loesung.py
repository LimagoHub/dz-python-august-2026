"""Block 2a - Variablen genauer betrachtet: id, Wert und Typ."""

x = 42
print("x =", x, ", Typ:", type(x), ", id:", id(x))

y = x
print("y = x  -> id(y):", id(y), ", x is y:", x is y)

y = 99
print("y = 99 -> id(x):", id(x), ", id(y):", id(y), ", x is y:", x is y)

for wert in (3.14, "Anna", True):
    print(f"Wert: {wert!r}, Typ: {type(wert)}, id: {id(wert)}")
