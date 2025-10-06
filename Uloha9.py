a=int(input("vypíš začiatok intervalu"))
b=int(input("vypíš koniec intervalu"))
for i in range(a,b+1):
    if i% 2 !=0:
        print(i)