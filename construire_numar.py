'''
    Se citește de la tastatură un număr natural n. 
    Să se construiască un număr m care să conțină la început cifrele impare
    ale lui n (în ordinea în care acestea apar în n), 
    iar la final cifrele pare ale lui n (în ordinea inversă a apariției lor în n).
    De exemplu, dacă n=231485, numărul m va fi 315842.
'''

# n = 231485
n = int(input("n = "))
m = 0
pas_prefix = 1


while n > 0:
    ultima_cifra = n % 10

    if ultima_cifra % 2:
        # impar 5 1 3 => 315
        m = ultima_cifra * pas_prefix + m
        print(m)
    else:
        # par
        m = m * 10 + ultima_cifra
        print(m)
    n //= 10
    pas_prefix *= 10

print(f'm={m}')
