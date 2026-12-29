# to be or not to be prime

n = 10
d = 2
is_prime = True

if n < 2:
    is_prime = False

while n >= d**2 and is_prime:
    if n % d == 0:
        is_prime = False
    else:
        d += 1

if is_prime:
    print("DA")
else:
    print("NU")