# gaseste cifra maxima a unui numar introdus

n = int(input('n = '))

nr = n  # pastram n intact pentru afisare finala
cifra_maxima = 0

while nr > 0:
    ultima_cifra = n % 10

    if ultima_cifra > cifra_maxima:
        cifra_maxima = nr % 10

    nr //= 10  # renuntam la ultima cifra

print(f"Cifra maxima a numarului {n} este {cifra_maxima}")
