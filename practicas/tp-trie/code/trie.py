from linkedlist import LinkedList, add


class Trie:
    def __init__(self):
        self.root = TrieNode()


class TrieNode:
    def __init__(self):
        self.parent = None
        self.children = LinkedList()
        self.key = None
        self.isEndOfWord = False


def search(L: LinkedList, element):
    currentNode = L.head

    while currentNode is not None:
        if currentNode.value.key == element:
            return currentNode.value

        currentNode = currentNode.nextNode

    return None


def insert(T: Trie, element):
    if element is None:
        return

    insertTR(T.root, element)


def insertTR(nodo: TrieNode, resto: str):
    if resto == "":
        nodo.isEndOfWord = True
        return

    primer_caracter = resto[0]
    resto1 = resto[1:]

    hijo = search(nodo.children, primer_caracter)

    if hijo is None:
        hijo = TrieNode()
        hijo.key = primer_caracter
        hijo.parent = nodo
        add(nodo.children, hijo)

    insertTR(hijo, resto1)


def searchT(T: Trie, element: str) -> bool:
    if element is None:
        return False

    return searchTR(T.root, element)


def searchTR(nodo: TrieNode, resto: str) -> bool:
    if resto == "":
        return nodo.isEndOfWord

    primer_caracter = resto[0]
    resto1 = resto[1:]

    hijo = search(nodo.children, primer_caracter)

    if hijo is None:
        return False

    return searchTR(hijo, resto1)


def delete(T: Trie, element: str) -> bool:
    if element is None:
        return False

    return deleteTR(T.root, element)


def deleteTR(nodo: TrieNode, resto: str) -> bool:
    if resto == "":
        if not nodo.isEndOfWord:
            return False

        nodo.isEndOfWord = False
        return True

    primer_caracter = resto[0]
    resto1 = resto[1:]

    hijo = search(nodo.children, primer_caracter)

    if hijo is None:
        return False

    eliminado = deleteTR(hijo, resto1)

    if not eliminado:
        return False

    if not hijo.isEndOfWord and hijo.children.head is None:
        eliminarNodoLista(nodo.children, hijo)

    return True


def eliminarNodoLista(L: LinkedList, elemento: TrieNode):
    actual = L.head
    anterior = None

    while actual is not None:
        if actual.value is elemento:
            if anterior is None:
                L.head = actual.nextNode
            else:
                anterior.nextNode = actual.nextNode

            return

        anterior = actual
        actual = actual.nextNode


def autoCompletar(T: Trie, cadena: str) -> str:
    if cadena is None:
        return ""

    actual = T.root

    for caracter in cadena:
        actual = search(actual.children, caracter)

        if actual is None:
            return ""

    if actual.isEndOfWord:
        return ""

    resultado = ""

    while True:
        primer_hijo = actual.children.head

        if primer_hijo is None:
            return resultado

        if primer_hijo.nextNode is not None:
            return ""
        
        hijo = primer_hijo.value
        resultado += hijo.key
        actual = hijo

        if actual.isEndOfWord:
            return resultado

    
    
    

  