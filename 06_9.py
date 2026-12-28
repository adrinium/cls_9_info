# 1)Ce valori vor fi afișate după execuția următoarei secvențe de instrucțiuni?
lista = []
for i in range(5):
    lista.append((i+1)*10)

for i in range(1, 5):
    lista[i] -= lista[i-1]

print(f"1) {lista}")
# [10,10,20,20,30]

# 2) Ce valori vor fi afișate după execuția următoarei secvențe de instrucțiuni?
lista_nr = []
for i in range(10):
    lista_nr.append(i*i + i)

print(f'2) Lista intermediara: {lista_nr}')
# [0,2,6,12,20,30,42,56,72,90]

i = 0
while i < len(lista_nr):
    # elimina elementele listei care se termina in 0
    if lista_nr[i] % 10 == 0:           
        # remove() primeste ca arg valoarea, nu un indice.
        lista_nr.remove(lista_nr[i])
        # lista_nr.pop(i)               # pop() primeste indice
    else:
        i += 1
print(f"2) Lista finala: {lista_nr}")
# [2,6,12,42,56,72]

# 3) Completează spațiile lacunare din următoarea secvență de instrucțiuni,
#    astfel încât, după executarea acesteia, pe ecran să se afișeze:
#    [7, 27, 47, 67, 87, 107, 127, 147, 167, 187]

lista = list()

for i in range(10):
    lista.append(i*20 + 7)

print(f"3) {lista}")
