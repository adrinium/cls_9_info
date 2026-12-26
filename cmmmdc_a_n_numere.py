'''
    Se citește n, un număr natural nenul, 
    apoi se citesc n valori naturale nenule. 
    Scrie un program care să calculeze
    cel mai mare divizor comun al celor n numere citite
'''

n = int(input('nr de valori = '))
valoare = int(input('valoare = '))

for _ in range(n-1): # n-1 pt ca avem deja prima valoare citita mai sus
    val = int(input('valoare = '))
    while val > 0:
        rest = valoare % val
        valoare = val
        val = rest

print(f"cmmdc = {valoare}")
