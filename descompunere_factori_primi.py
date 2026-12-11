
n = int(input("n = "))

d = 2

while n > 1:
    p = 0

    while n % d == 0:
        n //= d
        p += 1

    if p > 0: print(d, p)
    
    d += 1