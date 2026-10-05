from linkedlist import LinkedList

class Node:
    def __init__(self, value=None, key=None):
        self.value = value
        self.nextNode = None
        self.key = key


def add(L: LinkedList, element, key) -> None:
    currentNode = Node(element, key)
    currentNode.nextNode = L.head
    L.head = currentNode


def insert(D: list, key: int, value):
    value_k = key % len(D)

    if D[value_k] is None:
        D[value_k] = LinkedList()

    current = D[value_k].head

    while current is not None:
        if current.key == key:
            current.value = value
            return D

        current = current.nextNode

    add(D[value_k], value, key)

    return D


def search(D: list, key: int):
    value_k = key % len(D)

    if D[value_k] is None:
        return None

    current = D[value_k].head

    while current is not None:
        if current.key == key:
            return current.value

        current = current.nextNode

    return None


def delete(D: list, key: int):
    value_k = key % len(D)

    if D[value_k] is None:
        return D

    current = D[value_k].head

    while current is not None:
        if current.key == key:
            current.key = None
            current.value = None
            return D

        current = current.nextNode

    return D
        
            
                
            
        


            

        

        
