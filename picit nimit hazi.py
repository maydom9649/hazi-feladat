#1.1 feladat#
nevek = []
nev = " "

while nev != "":
    nev = input("Név: ")
    if nev:
        nevek.append(nev)

print(*nevek)

#1.2 feladat#
print()
print("=" * 30)
print()

nevek = []
print("Név bevitele (max 3)")

while True:
    if len(nevek) >= 3:
        print("Maximum elérve! Nincs lehetőség újabb név megadására.")
        break
    
    nev = input(f"Név ({len(nevek)+1}/3): ")
    
    if nev == "":
        break
    
    nevek.append(nev)

print()
print("Bevitt nevek:")
for nev in nevek:
    print("- " + nev)

#2.1 feladat#
print("Add meg az 'a' betuvel kezdodo szavakat")
print("Ha csak entert nyomsz, vege.")

lista = []

while True:
    be = input("Szo: ")
    
    if be == "":
        break
    
    
    if be[0] == 'a':
        lista.append(be)

print()
print("Az elmentett szavak:")
if len(lista) > 0:
    for s in lista:
        print(s)
    print(f"Osszesen: {len(lista)} szo")
else:
    print("Nem volt jo szo.")

#2.2 feladat#
lista = []

while True:
    be = input("Szo: ")
    
    if be == "":
        break
    
    
    if be[0] == 'a' or be[0] == 'A':
        lista.append(be)

print()
print("Az elmentett szavak:")
if len(lista) > 0:
    for s in lista:
        print(s)
    print(f"Osszesen: {len(lista)} szo")
else:
    print("Nem volt jo szo.")

    
    #3. feladat#
    import random

szamlista = []

for i in range(1, 11):
    veletlen = random.randint(0, 50)
    print(f"{i}. szam: {veletlen}", end="")
    
    if veletlen % 4 == 0:
        szamlista.append(veletlen)
        print(" oszthato 4-gyel")
    else:
        print(" -> nem jo")

print()
print("=" * 30)
print("Vegeredmeny:")
print(f"{len(szamlista)} db 4-gyel oszthato szam:")
if szamlista:
    for szam in szamlista:
        print(f"- {szam}")
else:
    print("Nem talaltam ilyen szamot.")