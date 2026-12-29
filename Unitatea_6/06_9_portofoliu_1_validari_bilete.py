'''
Un sistem de transport public înregistrează, în ordine, numărul de validări 
făcute la fiecare poartă de acces dintr-o stație, pe parcursul unei zile. 
Lista conține numărul de persoane care au trecut prin fiecare poartă, în ordinea instalării porților. 
Se dorește analiza doar a porților aflate la indici impari (1, 3, 5, … — considerate porți de ieșire). 
Dintre acestea, se iau în calcul doar porțile prin care a trecut un număr par de persoane 
(un flux par fiind considerat „echilibrat”). 
Scrie o funcție care primește lista cu numărul de validări de la fiecare poartă 
și calculează numărul total de persoane care au trecut prin porțile de ieșire cu flux par. 
De exemplu, pentru lista [3,4,6,8,7,3] funcția va returna valoarea 12
'''


def get_numar_total_persoane(lista_validari):
    dimensiune_lista = len(lista_validari)
    numar_total_de_persoane = 0

    for i in range(1, dimensiune_lista, 2):
        if lista_validari[i] % 2 == 0:
            numar_total_de_persoane += lista_validari[i]

    return numar_total_de_persoane


# Testam functia
numar_de_porti = int(input('Numar de porti = '))
lista = []
for item in range(numar_de_porti):
    print(f'Poarta {item+1}:', end=' ')
    validari = int(input('nr. validari = '))
    lista.append(validari)

print('Numar total de persoane = ', get_numar_total_persoane(lista))
