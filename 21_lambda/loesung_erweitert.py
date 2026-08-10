"""Block 21 - Erweiterung: Sortieren nach mehreren Kriterien."""

woerter = ["Banane", "Kiwi", "Apfel", "Feige", "Birne"]
sortiert = sorted(woerter, key=lambda wort: (len(wort), wort))
print(sortiert)
