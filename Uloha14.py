a = int(input("Napíš začiatok intervalu: "))
b = int(input("Napíš koniec intervalu: "))

pocet = 0

for i in range(a, b + 1):
    if i % 8 == 0:
        pocet += 1

print(pocet)

