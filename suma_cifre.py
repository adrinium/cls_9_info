# Se citește de la tastatură un număr natural n. Să se calculeze suma cifrelor lui n

n = int(input("Numar = "))

suma = 0

while n > 0:
    ultima_cifra = n % 10
    suma += ultima_cifra
    n //= 10

print(f"Suma cifrelor este {suma}")
