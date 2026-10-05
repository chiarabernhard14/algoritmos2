from dictionary import insert, search

def comprimir(cadena):
    if cadena == "":
        return cadena

    H = [None] * len(cadena)

    resultado = ""
    anterior = cadena[0]

    insert(H, ord(anterior), 1)

    for i in range(1, len(cadena)):
        actual = cadena[i]

        if actual == anterior:
            cantidad = search(H, ord(actual))
            insert(H, ord(actual), cantidad + 1)

        else:
            cantidad = search(H, ord(anterior))
            resultado += anterior + str(cantidad)

            insert(H, ord(actual), 1)
            anterior = actual

    cantidad = search(H, ord(anterior))
    resultado += anterior + str(cantidad)

    if len(resultado) >= len(cadena):
        return cadena

    return resultado