# afisarea divizorilor unui numar
# daca b % a == 0, inseamna ca a este divizor al lui b
# 1 si n sunt deja divizori
# range(2, n//2 + 1)

n = int(input("n = "))
print(f"Divizorii numarului {n} sunt:", end=' ')
print(1, end=' ')

if n > 1:
    for d in range(2, n//2 + 1):
        if n % d == 0:
            print(d, end=' ')

print(n, end=' ')
