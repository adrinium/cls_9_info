'''
    Se citește de la tastatură un număr natural n. 
    Să se calculeze suma cifrelor lui n
'''

n = int(input("Numar = "))

suma = 0

while n > 0:
    ultima_cifra = n % 10       # salvam ultima cifra
    suma += ultima_cifra        # suma = suma + ultima_cifra
    n //= 10                    # renuntam la ultima cifra: 1234 devine 123

print(f"Suma cifrelor este {suma}")
