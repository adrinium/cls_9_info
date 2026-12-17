# find prime numbers greater than 2 and less than n

n = 55

for item in range(2, n):
    is_prime = True

    for p in range(2, int(item ** 0.5) + 1): # item ** 0.5 inseamna radical din item
        if item % p == 0:
            is_prime = False
            break               # oprim bucla for cand am gasit primul divizor

    if is_prime:
        print(item, end=' ')