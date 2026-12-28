'''
    Determina forma ireductibila a unei fracții citite din `fractii.in`.

    Fișierul de intrare trebuie să conțină numărătorul și numitorul, ca
    numere întregi separate prin spații. Programul apelează
    `get_forma_ireductibila`, afișează perechea obținută în terminal și o
    scrie în `fractii.out`, cu valorile separate printr-un spațiu.
'''
# Deocamdata lucram cu o singura fractie citita / scrisa
# TODO: prelucreaza mai multe fractii

# Valorile citite din fișier și perechea returnată de funcție.
fractii_initiale = []
fractii_ireductibile = []


def get_forma_ireductibila(numarator, numitor):
    '''
        Încearcă să simplifice fracția și returnează [numărător, numitor].
        Verifică divizorii comuni mai mari decât 2, pornind de la jumătatea
        numitorului și coborând. Parametrii sunt numerele întregi care
        alcătuiesc fracția.
    '''

    if numarator == 1:
        return [numarator, numitor]

    d = numitor//2
    while d > 2:
        if numarator % d == 0 and numitor % d == 0:
            numarator /= d
            numitor /= d
        d -= 1
    return [int(numarator), int(numitor)]


# Citește numărătorul și numitorul fracției din fișierul de intrare.
with open('fractii.in', 'r') as f_read:
    fractii_initiale = [int(value) for value in f_read.read().split()]
    fractii_ireductibile = get_forma_ireductibila(
        fractii_initiale[0], fractii_initiale[1])

# Afișează perechea obținută și o scrie în fișierul de ieșire.
print(fractii_ireductibile)

with open('fractii.out', 'w') as f_write:
    f_write.write(" ".join(map(str, fractii_ireductibile)))
