# gaseste cifra maxima a unui numar introdus

n = int(input('n = '))

nr = n  # pastram n intact pentru afisare finala
cifra_maxima = 0

while nr > 0:
    if nr % 10 > cifra_maxima:
        cifra_maxima = nr % 10

    nr //= 10


print(f"Cifra maxima a numarului {n} este {cifra_maxima}")
