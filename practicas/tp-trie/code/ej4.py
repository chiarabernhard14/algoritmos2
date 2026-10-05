from trie import *
def palabras_prefijo_longitud(T: Trie, p: str, n: int) -> list:
    M = []

    if p is None or n < 0 or n < len(p):
        return M

    actual = T.root

    for caracter in p:
        actual = search(actual.children, caracter)

        if actual is None:
            return M
    N = list(p)

    buscar_palabras(actual, n - len(p), N, M)

    return M


def buscar_palabras(nodo: TrieNode, n_restante: int, N: list, M: list):

    if n_restante == 0:
        if nodo.isEndOfWord:
            M.append("".join(N))
        return

    actual = nodo.children.head

    while actual is not None:
        hijo = actual.value

        N.append(hijo.key)

        buscar_palabras(hijo, n_restante - 1, N, M)

        N.pop()

        actual = actual.nextNode