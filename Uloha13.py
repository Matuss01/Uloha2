a = int(input("Napíš koniec intervalu: "))
vystup = 0

for i in range(1, a + 1):
    if i % 2 == 0:
        vystup = vystup + i

print(vystup)