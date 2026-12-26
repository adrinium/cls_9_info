'''
    Un inginer lucrează la proiectarea unor plăci pătrate 
    pentru acoperirea unei suprafețe de arie n cm2 (n>1).
    Pentru ca plăcile să se potrivească perfect, aria totală 
    trebuie să fie un pătrat perfect, adică să poată fi scrisă ca aria
    unui pătrat cu lungimea laturii număr natural. 
    Pentru a ajusta suprafața inițială, inginerul poate mări aria prin
    înmulțirea cu un număr natural k. Scrie un program 
    care să determine cel mai mic număr natural nenul k, astfel
    încât produsul n*k să fie un pătrat perfect. 
    De exemplu, dacă n=12, atunci k=3, deoarece n*k=36=6**2
'''

n = int(input("n = "))
d = 2  # divizor
k = 1

while d * d <= n:
    exponent = 0
    while n % d == 0:
        n //= d
        exponent += 1
    if exponent % 2 == 1:
        k *= d
    d += 1

if n > 1:
    k *= n

print(k)
