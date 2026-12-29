'''
Recorduri zilnice de vânzări
O firmă înregistrează în fiecare zi suma vânzărilor zilnice. 
Managerul vrea să vadă evoluția „celui mai bun rezultat de până acum”. 
Pentru fiecare zi, dorește să știe care este cea mai mare vânzare zilnică 
înregistrată până în acea zi.
Scrie o funcție denumită record care citește valorile zilnice din fișierul vanzari.in 
și care construiește o listă unde elementul de pe poziția i reprezintă cea mai mare vânzare dintre primele i + 1 zile. 
Funcția va returna lista construită
'''


'''
Fiecare zi este pe un singur rand, cu valori vanzari separate de spatiu
'''


def record():
    lista_finala = list()
    cel_mai_bun_rezultat = 0
    with open('vanzari.in', 'r') as f_read:
        # Parcurgem rand cu rand (zi cu zi)
        for rand in f_read:
            # Transformam randul citit in lista de valori
            vanzari = [int(value) for value in rand.split()]

            for i in vanzari:
                if i > cel_mai_bun_rezultat:
                    cel_mai_bun_rezultat = i
            lista_finala.append(cel_mai_bun_rezultat)

    return lista_finala


# if este necesar pentru a nu se executa la import din alt fisier
if __name__ == "__main__":
    print(f'Lista cu cele evolutia celor mai bune vanzari: {record()}')
