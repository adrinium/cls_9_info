""" 
    Se citesc de la tastatură un număr natural n, o poziție poz și o cifră c. 
    Să se insereze cifra c pe poziția poz în n,
    considerând că pozițiile cifrelor sunt numerotate începând cu 0, de la dreapta la stânga.
    De exemplu, dacă n=32845, poz=3 și c=0, după inserare n va fi 320845 
"""

# n = 32845
n = int(input("n = "))

# poz = 3
poz = int(input("poz = "))

# c = 0
c = int(input("c = "))
# rezultat = 320845

prefix = n // (10 ** poz)
print(f"Prefix = {prefix}")

sufix = n % (10 ** poz)
print(f"Sufix = {sufix}")

prefix = prefix * 10 + c
print(f"Prefix nou = {prefix}")

rezultat = prefix * (10**poz) + sufix

print(f"Rezultat = {rezultat}")
