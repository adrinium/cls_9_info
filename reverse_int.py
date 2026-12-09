# oglindirea unui numar


while True:
    try:
        numar = int(input("introdu un numar intreg: "))
        break
    except:
        continue

oglindit = 0

while numar > 0:
    last_digit = numar % 10
    oglindit = oglindit * 10 + last_digit
    numar = numar // 10

print(f"Ogliditul numarului introdus este: {oglindit}")
