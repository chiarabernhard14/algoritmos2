
from trie import * 
def iguales(T1: Trie, T2: Trie) -> bool:
    if T1.root is None or T2.root is None:
        return T1.root is None and T2.root is None

    return igualesTR(T1.root, T2.root)


def igualesTR(nodo1: TrieNode, nodo2: TrieNode) -> bool:
    if nodo1.isEndOfWord != nodo2.isEndOfWord:
        return False

    actual = nodo1.children.head

    while actual is not None:
        hijo1 = actual.value
        hijo2 = search(nodo2.children, hijo1.key)

        if hijo2 is None:
            return False

        if not igualesTR(hijo1, hijo2):
            return False

        actual = actual.nextNode

    return True