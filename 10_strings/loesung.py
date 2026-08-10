"""Block 10 - Strings vertiefen."""

text = "Python macht richtig viel Spaß"

print(text.upper())
print(text.lower())
print("'Spaß' kommt vor:", "Spaß" in text)

woerter = text.split()
print(woerter)
print("Anzahl Wörter:", len(woerter))

zusammengefuegt = "-".join(woerter)
print(zusammengefuegt)

print(text[0:6])
print(text[-5:])
print(text[::-1])

name = "  Anna  "
name_bereinigt = name.strip()
print(f"[{name_bereinigt}]")
