'''
    Se citesc de la tastatură două numere întregi x și y. 
    Scrie un program care determină și afișează cea mai mare 
    dintre valorile citite (valoarea maximă)
'''


x = int(input("x = "))
y = int(input("y = "))
maxim  = 0

if x > y:
    maxim = x
elif x < y:
    maxim = y
else:
    maxim = 'numere egale'

print(f"Valoare maxima = {maxim}")