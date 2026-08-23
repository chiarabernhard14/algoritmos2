def ordenar(lista: list) -> list:

    n = len(lista)

    if n == 0:
        return lista

    position_pivote = n // 2 - 1 if n % 2 == 0 else n // 2
    pivote = lista[position_pivote]

    menores = []
    mayores = []
    for idx, x in enumerate(lista):
        if idx == position_pivote:
            continue
        if x < pivote:
            menores.append(x)
        else:
            mayores.append(x)

    mitad_menores = len(menores) // 2
    lugares_de_mayores_al_frente = position_pivote - mitad_menores

    frente = menores[:mitad_menores] + mayores[:lugares_de_mayores_al_frente]
    resto = menores[mitad_menores:] + mayores[lugares_de_mayores_al_frente:]

    return frente + [pivote] + resto

mi_lista = [1,6,7,8,5,4,2,3,9]
nueva_lis = ordenar(mi_lista)   
print(nueva_lis) 
