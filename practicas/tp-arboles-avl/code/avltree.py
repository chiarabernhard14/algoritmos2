class AVLTree:
	def __init__(self):
		self.root = None

class AVLNode:
	def __init__(self, key, value=None):
			self.key = key
			self.value = value
			self.bf = 0
			self.parent = None
			self.leftnode = None
			self.rightnode = None
			
        
def search(B: AVLTree, element) -> int:
    if B.root is None:
        return None
    return _searchR(B.root, element)

def _searchR(current: AVLNode, element):
    if current is None:
        return None

    if current.value == element:
        return current.key

    found = _searchR(current.leftnode, element)
    if found is not None:
        return found

    return _searchR(current.rightnode, element)

def access(B: AVLTree, key: int):
    if B.root is None:
        return None

    return accessR(B.root, key)

def accessR(current: AVLNode, key: int):
    if current is None:
        return None

    if current.key == key:
        return current.value

    if key < current.key:
        return accessR(current.leftnode, key)

    return accessR(current.rightnode, key)


def obtenerPadre(current: AVLNode, current_hijo: AVLNode) -> AVLNode:
    if current.leftnode == current_hijo or current.rightnode == current_hijo:
        return current
    
    elif current_hijo.key < current.key:
        return obtenerPadre(current.leftnode, current_hijo) 
    else: 
        return obtenerPadre(current.rightnode, current_hijo) 
    
def rotateLeft(B: AVLTree, current: AVLNode) -> AVLNode:
    
    if B.root is None:
        return None

    if current.rightnode is None: 
        return None

    if current.rightnode.leftnode is not None: 
        hijo = current.rightnode.leftnode
    else: 
         hijo = None

    node = current.rightnode

    if B.root is current: 
        B.root = node
        node.parent = None
        node.leftnode = current
        current.parent = node
        current.rightnode = hijo
        if hijo is not None:
            hijo.parent = current

        return node.key

    padre = obtenerPadre(B.root, current)

    if padre.rightnode == current: 
        padre.rightnode = node
    else:
        padre.leftnode = node

    node.parent = padre
    node.leftnode = current
    current.parent = node
    current.rightnode = hijo

    if hijo is not None:
        hijo.parent = current

    return node
    
    

def rotateRight(B: AVLTree, current: AVLNode) -> AVLNode:
    
    if B.root is None:
        return None

    if current.leftnode is None: 
        return None

    if current.leftnode.rightnode is not None: 
        hijo = current.leftnode.rightnode
    else: 
         hijo = None

    node = current.leftnode

    if B.root is current: 
        B.root = node
        node.parent = None
        node.rightnode = current
        current.parent = node
        current.leftnode = hijo
        if hijo is not None:
            hijo.parent = current
        return node.key 

    padre = obtenerPadre(B.root, current)

    if padre.rightnode == current: 
        padre.rightnode = node
    else:
        padre.leftnode = node

    node.parent = padre
    node.rightnode = current
    current.parent = node
    current.leftnode = hijo
    if hijo is not None:
        hijo.parent = current

    return node


def altura(current: AVLNode) -> int:
    
    if current is None:
        return -1 

    if current.rightnode is None and current.leftnode is None:
         return 0

    if current.rightnode is None and current.leftnode is not None:
         return altura(current.leftnode) + 1
    
    if current.rightnode is not None and current.leftnode is None:
        return altura(current.rightnode) + 1
    
    return max(altura(current.leftnode), altura(current.rightnode)) + 1
    
    
     
def calculateBalance(B: AVLTree) -> AVLTree:
    calculateBalanceR(B.root)
    return B


def calculateBalanceR(current: AVLNode) -> None:
    if current is None:
        return

    calculateBalanceR(current.leftnode)
    calculateBalanceR(current.rightnode)
    current.bf = altura(current.leftnode) - altura(current.rightnode)

def balance_correcto(current: AVLNode)->AVLNode:
    if current is None:
        return None

    if abs(current.bf) > 1:
        return current

    izquierda = balance_correcto(current.leftnode)
    if izquierda is not None:
        return izquierda

    return balance_correcto(current.rightnode)

def reBalance(B: AVLTree) -> AVLTree:
    calculateBalance(B)


    nodo_discordante = balance_correcto(B.root)

    while nodo_discordante is not None:

        if nodo_discordante.bf > 1:

            if nodo_discordante.leftnode.bf < 0:

                rotateLeft(B, nodo_discordante.leftnode)

            rotateRight(B, nodo_discordante)

        else:

            if nodo_discordante.rightnode.bf > 0:
                
                rotateRight(B, nodo_discordante.rightnode)

            rotateLeft(B, nodo_discordante)

        calculateBalance(B)
        nodo_discordante = balance_correcto(B.root)

    return B



              
def insert(B: AVLTree, element, key: int) -> int:
    newNode = AVLNode(key, element)

    if B.root is None:
        B.root = newNode
        return newNode.key

    return insertR(newNode, B.root, B)


def insertR(newNode: AVLNode, current: AVLNode, B: AVLTree) -> int:
    if newNode.key == current.key:
        return None

    if newNode.key < current.key:
        if current.leftnode is None:
            current.leftnode = newNode
            newNode.parent = current
        else:
            insertR(newNode, current.leftnode, B)

    else:
        if current.rightnode is None:
            current.rightnode = newNode
            newNode.parent = current
        else:
            insertR(newNode, current.rightnode, B)

    current.bf = altura(current.leftnode) - altura(current.rightnode)

    if current.bf > 1:
        hijo = current.leftnode
        hijo.bf = altura(hijo.leftnode) - altura(hijo.rightnode)

        if hijo.bf < 0:
            rotateLeft(B, hijo)

        rotateRight(B, current)

    elif current.bf < -1:
        hijo = current.rightnode
        hijo.bf = altura(hijo.leftnode) - altura(hijo.rightnode)

        if hijo.bf > 0:
            rotateRight(B, hijo)

        rotateLeft(B, current)

    return newNode.key



def obtenerNodo(current: AVLNode, key: int) -> AVLNode:
    if current is None:
        return None

    if current.key == key:
        return current

    if key < current.key:
        return obtenerNodo(current.leftnode, key)

    return obtenerNodo(current.rightnode, key) 


def mayorMenores(current: AVLNode)-> AVLNode:
    if current.rightnode is None:
        return current
    else:
        return mayorMenores(current.rightnode)
   
def delete(B: AVLTree, element) -> int:
    
    if B.root is None:
        return None
    
    key = search(B, element)
    
    if key is None:
        return None
    
    node = obtenerNodo(B.root, key)
    

    if node.leftnode is None and node.rightnode is None:
        if node == B.root:
            B.root = None
        elif node.parent.leftnode == node:
            node.parent.leftnode = None
        else:
            node.parent.rightnode = None

        
    
    
    elif node.leftnode is None or node.rightnode is None:
        hijito = node.leftnode if node.leftnode else node.rightnode

        if node == B.root:
            B.root = hijito
            hijito.parent = None
        else:
            hijito.parent = node.parent
            if node.parent.leftnode == node: 
                node.parent.leftnode = hijito
            else: 
                node.parent.rightnode = hijito
    
    else:         
        newNode = mayorMenores(node.leftnode)
        node.key, node.value = newNode.key, newNode.value
        if newNode.parent.rightnode == newNode:
            newNode.parent.rightnode = newNode.leftnode
        else:
            newNode.parent.leftnode = newNode.leftnode
        if newNode.leftnode is not None:
            newNode.leftnode.parent = newNode.parent

    reBalance(B)
    
    return key


    
