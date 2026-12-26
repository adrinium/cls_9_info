'''
    Scrie un program care, pentru fiecare fracție din fișierul de intrare:
    - determină forma ireductibilă a fracției (prin simplificare),
    - afișează rezultatul în fișierul de ieșire fractii.out, 
      scriind numărătorul și numitorul pe aceeași linie,
      separați printr-un spațiu.
'''
# folosim tipul list
# deocamdata cu o singura linie in fractii.in

fractii = []
fractii_ireductibile = []

def get_forma_ireductibila(numarator, numitor):
    if numarator == 1: return [numarator, numitor]

    d = numitor//2
    while d > 2:
        if numarator % d == 0 and numitor % d == 0:
            numarator /= d
            numitor /= d
        d -= 1
    return [int(numarator), int(numitor)]



with open('fractii.in', 'r') as f_read:
    fractii = [int(value) for value in f_read.read().split()]
    fractii_ireductibile = get_forma_ireductibila(fractii[0], fractii[1])

# verificam si in terminal rezultatul
print(fractii_ireductibile)

with open('fractii.out', 'w') as f_write:
    f_write.write(" ".join(map(str, fractii_ireductibile)))