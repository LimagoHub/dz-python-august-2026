"""Block 5 - Schleifen (for/while)."""

for zahl in range(1, 11):
    print(zahl)

summe = 0
for zahl in range(1, 101):
    summe += zahl
print("Summe 1 bis 100:", summe)

for zahl in range(2, 21, 2):
    print(zahl)

n = 100
while n != 0:
    n = n // 2
    print(n)
