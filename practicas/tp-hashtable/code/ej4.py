from dictionary import insert, search

def permutacion_caracteres(S: str, P: str) -> bool:
    if len(S) != len(P):
        return False

    H = [None] * (len(S) + 1)

    for caracter in S:
        key = ord(caracter)
        cantidad = search(H, key)

        if cantidad is None:
            insert(H, key, 1)
        else:
            insert(H, key, cantidad + 1)

    for caracter in P:
        key = ord(caracter)
        cantidad = search(H, key)

        if cantidad is None or cantidad == 0:
            return False

        insert(H, key, cantidad - 1)

    return True
