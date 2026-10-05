# se agrego a la clase AVLNode el atributo altura y se modificaro algunas funciones de avltree para mantener la complejidad deseada
from avltree import rebalancearNodo
class AVLTree:
    def __init__(self):
        self.root = None


class AVLNode:
    def __init__(self, key, value=None):
        self.key = key
        self.value = value
        self.bf = 0
        self.height = 0
        self.parent = None
        self.leftnode = None
        self.rightnode = None


def altura(current: AVLNode) -> int:
    if current is None:
        return -1
    return current.height


def actualizar(current: AVLNode) -> None:
    hi = altura(current.leftnode)
    hd = altura(current.rightnode)

    current.height = max(hi, hd) + 1
    current.bf = hi - hd
        
def rotateLeftNodo(current: AVLNode) -> AVLNode:
    node = current.rightnode
    padre = current.parent
    hijo = node.leftnode

    node.parent = padre
    node.leftnode = current

    current.parent = node
    current.rightnode = hijo

    if hijo is not None:
        hijo.parent = current

    actualizar(current)
    actualizar(node)

    return node


def rotateRightNodo(current: AVLNode) -> AVLNode:
    node = current.leftnode
    padre = current.parent
    hijo = node.rightnode

    node.parent = padre
    node.rightnode = current

    current.parent = node
    current.leftnode = hijo

    if hijo is not None:
        hijo.parent = current

    actualizar(current)
    actualizar(node)

    return node

def unirR(A: AVLNode, x: AVLNode, B: AVLNode) -> AVLNode:
    altura_A = altura(A)
    altura_B = altura(B)

    if abs(altura_A - altura_B) <= 1:
        x.leftnode = A
        x.rightnode = B

        if A is not None:
            A.parent = x

        if B is not None:
            B.parent = x

        actualizar(x)
        return x

    if altura_A > altura_B + 1:
        nuevoSubarbol = unirR(A.rightnode, x, B)

        A.rightnode = nuevoSubarbol
        nuevoSubarbol.parent = A

        return rebalancearNodo(A)

    nuevoSubarbol = unirR(A, x, B.leftnode)

    B.leftnode = nuevoSubarbol
    nuevoSubarbol.parent = B

    return rebalancearNodo(B)


def combinar_AVL(A: AVLTree, B: AVLTree, x: int) -> AVLTree:
    if A.root is not None:
        mayor_A = A.root
        while mayor_A.rightnode is not None:
            mayor_A = mayor_A.rightnode

        if mayor_A.key >= x:
            return None

    if B.root is not None:
        menor_B = B.root
        while menor_B.leftnode is not None:
            menor_B = menor_B.leftnode

        if x >= menor_B.key:
            return None

    nodo_x = AVLNode(x, x)

    nuevo = AVLTree()
    nuevo.root = unirR(A.root, nodo_x, B.root)

    nuevo.root.parent = None
    return nuevo

  

        
        
        
            