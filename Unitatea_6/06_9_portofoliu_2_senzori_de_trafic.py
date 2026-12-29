'''
Un oraș folosește senzori pentru a măsura viteza medie a mașinilor 
pe un bulevard la intervale regulate. 
Lista conține valorile măsurate în km/h. Uneori, senzorul nu funcționează 
și înregistrează valoarea 0, care înseamnă „date lipsă”, nu viteză reală. 
Pentru analiză statistică, valorile lipsă trebuie înlocuite cu viteza medie reală a traficului
(calculată doar din măsurătorile valide). 
Scrie o funcție care primește lista de măsurători și înlocuiește fiecare 0 cu
media aritmetică a valorilor nenule din listă.
'''

''' 
Specificam tipul arg si return pentru a ne asigura
ca primim o lista si returnam o lista <class 'list'>
Specificare tipurilor de date NU este obligatorie
'''
def get_lista_finala(lista_valori: list) -> list:
    suma = 0
    contor = 0
    media = 0

    for item in lista_valori:
        if item != 0:
            suma += item
            contor += 1

    media = suma / contor
    
    # verificam media
    print(f"Media vitezelor diferite de 0: {media}")

    for i in range(len(lista_valori)):
        if lista_valori[i] == 0:
            lista_valori[i] = media

    return lista_valori

# testam functia
lista_valori = [20,0,30,40,0,50]
print(f"Lista finala: {get_lista_finala(lista_valori)}")