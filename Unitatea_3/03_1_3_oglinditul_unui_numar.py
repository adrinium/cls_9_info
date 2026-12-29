# oglinditul unui numar

# exemplu standard de bucla care interzice
# utilizatorului sa introduca altceva
# in afara numerelor intregi
while True:
    try:
        numar = int(input("introdu un numar intreg: "))
        break
    except:
        continue

oglindit = 0

while numar > 0:
    # extragem ultima cifra. Ex. din 1234 luam 4
    last_digit = numar % 10

    # adaugam ultima cifra extrasa mai sus
    oglindit = oglindit * 10 + last_digit

    # renuntam la ultima cifra. Ex. 1234 devine 123
    numar = numar // 10

print(f"Ogliditul numarului introdus este: {oglindit}")
