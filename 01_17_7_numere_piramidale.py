'''
    Numerele piramidale se definesc ca fiind sumele parțiale 
    ale șirului pătratelor perfecte 1, 4, 9, 16, 25, ... .
    De exemplu, primele 5 numere piramidale sunt 1, 5, 14, 30, 55. 
    Scrie un algoritm care să afișeze primele n numere piramidale.
'''


n = int(input("n = "))
suma_partiala = 0

for item in range(1, n+1):
    suma_partiala += item**2
    print(suma_partiala, end=', ')
