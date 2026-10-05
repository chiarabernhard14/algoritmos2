from trie import *
def existen_invertidas(T: Trie) -> bool:
    if T.root is None:
        return False

    N = []
    return buscar_invertidasTR(T, T.root, N)


def buscar_invertidasTR(T: Trie, nodo: TrieNode, N: list) -> bool:
    if nodo.isEndOfWord:
        palabra = "".join(N)
        invertida = palabra[::-1]

        if palabra != invertida and searchT(T, invertida):
            return True

    actual = nodo.children.head

    while actual is not None:
        hijo = actual.value

        N.append(hijo.key)

        if buscar_invertidasTR(T, hijo, N):
            return True

        N.pop()

        actual = actual.nextNode

    return False