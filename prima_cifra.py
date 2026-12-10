# gaseste prima cifra a unui numar

n = int(input("n = "))
u = n

while u > 9:
    u //= 10

print(f"Prima cifra a numarului {n} este {u}")
