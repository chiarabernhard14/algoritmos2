from  dictionary import *

def buscar_rk(s, p):
    k = len(p)
    l = len(s)

    if k == 0:
        return 0
    if k > l:
        return -1

    D = [None] * (l - k + 1)
    alto = 1
    for _ in range(k - 1):
        alto = (alto * 256) % 1_000_000_007

    hash_p = 0
    hash_v = 0
    for i in range(k):
        hash_p = (hash_p * 256 + ord(p[i])) % 1_000_000_007
        hash_v = (hash_v * 256 + ord(s[i])) % 1_000_000_007

    for i in range(l - k + 1):
        lista = search(D, hash_v)
        if lista is None:
            insert(D, hash_v, [i])
        else:
            lista.append(i)

        if i + k < l:
            hash_v = (hash_v - ord(s[i]) * alto) % 1_000_000_007
            hash_v = (hash_v * 256 + ord(s[i + k])) % 1_000_000_007

    candidatos = search(D, hash_p)
    if candidatos is None:
        return -1

    for idx in candidatos:
        if s[idx:idx + k] == p:
            return idx

    return -1