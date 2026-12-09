'''
Se citesc de la tastatură un număr natural n și o poziție poz. Să se elimine din n cifra de pe poziția poz, considerând
că pozițiile cifrelor sunt numerotate începând cu 0, de la dreapta la stânga. De exemplu, dacă n=320845 și poz=3,
după eliminare n va fi 32845
'''

n = 320845
indice = 3

multiplu_de_10 = 10 ** indice

sufix = n % multiplu_de_10
print(f"Sufix = {sufix}")
prefix = n // (multiplu_de_10 * 10)
print(f"Prefix = {prefix}")
rezultat = prefix * multiplu_de_10 + sufix

print(f"Rezultatul este {rezultat}")