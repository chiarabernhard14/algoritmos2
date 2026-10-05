from dictionary import insert, search


def elemento_unico(L: list) -> bool:

    m = len(L)

    if m == 0:
        return True

    H = [None] * m

    for elemento in L:

        if search(H, elemento) is not None:
            return False

        insert(H, elemento, elemento)

    return True


        