from dictionary import insert, search

def subconjunto(S, T):

    H = [None] * len(T)

    for elemento in T:
        insert(H, elemento, elemento)

    for elemento in S:
        if search(H, elemento) is None:
            return False

    return True