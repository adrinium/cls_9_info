'''
    Se citesc de la tastatură trei numere întregi x, y și z.
    Scrie un program care determină și afișează cea mai
    mare dintre valorile citite (valoarea maximă)
'''


x = int(input('x = '))
y = int(input('y = '))
z = int(input('z = '))

maxim = x

if y > maxim:
    maxim = y
if z > maxim:
    maxim = z
if x == y and x == z:
    maxim = 'valori egale'

print(f'Valoare maxima = {maxim}')