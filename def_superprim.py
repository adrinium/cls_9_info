'''Un număr se numește superprim dacă fiecare prefix al său este număr prim'''

# Din fisierul/modulul def_este_prim.py
from def_este_prim import is_prime

def is_superprime(number: int) -> bool:
    while number > 0:
        if not is_prime(number):
            return False
        number //= 10
    return True

n = int(input("Introduceti un numar intreg pozitiv: "))
print(is_superprime(n))