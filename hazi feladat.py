##1. feladat##

for i in range(1, 11):
    if i % 2 == 0:
        print(i)
        
##2. feladat##

szam = 10
while szam >= 1:
    print(szam)
    szam -= 1

##3. feladat##

szam = 9
while szam >= 1:
    print(szam)
    szam -= 2

##4. feladat##

szoveg = input("Adjal szovegtr: ")
darab = int(input("Hanyszor irjam ki a szovegtr? "))

szamlalo = 0
while szamlalo < darab:
    print(szoveg)
    szamlalo += 1

##5. feladat##

szam = int(input("Adj paros szamtr: "))
        if szam % 2 == 0:
            print("Ez a szam paros")
            
        else:
            print("Ez a szam nem paros")

##6. feladat##

import random

db = 0
print("3-mal oszthatók:")

for _ in range(20):
    szam = random.randint(1, 12)
    if szam % 3 == 0:
        print(szam)
        db += 1

