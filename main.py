#1.feladat
# szam = int(input("Írj be egy pozitív egész számot: "))

# print(f"A szám kétszerese: {szam*2}")
# print(f"A szám heted része: {round(szam/7,2)}")
# print(f"3-mal osztva az egészrész: {szam//3} maradék: {szam%3}")
# if szam % 2 != 0:
#     print("A szám páratlan.")

#2.feladat
# print(type("anya"),type(5),type(3.14),type([1,2,3]))

#3.feladat
# i=1
# szamok=[]
# while i**2<=10000:
#     szamok.append(i**2)
#     i+=1
# print(','=.join([str(i1) for i1 in szamok]))

# for i in range(1,10000):
#     if i**2 < 10000:
#         szamok.append(i**2)

# print(','.join([str(i1) for i1 in szamok]))

#4.feladat
# a=1
# while a <=10:
#     print(a)
#     a+=1

#5.feladat
# for i in range(1,16):   
#     if i == 15:
#         print(i)
#     else:
#         print(i,end=",")
# i=1
# while i < 16:
#     print(i,end=",")
#     i+=1
# print()
# print(','.join(str(i1) for i1 in range(1,16)))

#6.feladat
#meccsek = ['ny', 'ny', 'v', 'd', 'd', 'd', 'v', 'v', 'ny', 'ny', 'd']
# nyertdb = meccsek.count("ny")
# dontetlendb=meccsek.count("d")
# print(f"Pontszám: {nyertdb*3+dontetlendb}")
# nydb=0
# db=0
# for meccs in meccsek:
#     if meccs == "ny":
#         nydb+=1
#     elif meccs == "d":
#         db+=1
# print(f"Pontszám: {nydb*3+db}")

#7.feladat
# jegyek=[]
# for i in range(1,9):
#     jegy=int(input(f"Kérem a(z) {i}. osztályzatot: "))
#     jegyek.append(jegy)

# print(','.join([str(i1) for i1 in jegyek ]))
# for j in jegyek:
#     print(j,end=",")
# szorzat=1
# for sz in jegyek:
#     szorzat*=sz
# print(f"Összegük: {sum(jegyek)} \t szurzatuk: {szorzat} \t atlag: {round(sum(jegyek)/len(jegyek),1)}")

#8.feladat
szamok=input("Írjál be 5 számot, szóközzel elválasztva: ").split()
for i in szamok:
    print(i)

