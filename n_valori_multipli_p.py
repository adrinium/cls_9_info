'''
    Se citesc de la tastatură două numere naturale nenule n și p, 
    apoi se citesc succesiv n valori întregi. Scrie un algoritm
    care să verifice dacă printre cele n valori citite există multipli ai lui p.
'''
# n = 3
# p = 3
n = int(input("numar de valori de introdus = "))
p = int(input("numar pe care verificam multipli = "))
exista = False

# se poate folosi si for cu range(n)
while n > 0:
    temp = int(input('numar = '))
    if temp % p == 0:
        exista = True
        # daca dorim sa ne oprim la primul multiplu adaugam break
        # break

    n -= 1

if exista:
    print(f"{p} are multipli")
else:
    print(f"{p} nu are multipli")
