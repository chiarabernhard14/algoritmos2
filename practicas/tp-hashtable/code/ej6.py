def codigo_a_entero(codigo):
    c1 = ord(codigo[0]) - ord('A')
    numero = int(codigo[1:5])

    c2 = ord(codigo[5]) - ord('A')
    c3 = ord(codigo[6]) - ord('A')
    c4 = ord(codigo[7]) - ord('A')

    k = (
        c1 * 10000 * (26 ** 3)
        + numero * (26 ** 3)
        + c2 * (26 ** 2)
        + c3 * 26
        + c4
    )

    return k


def h1(codigo, m):
    k = codigo_a_entero(codigo)
    return k % m


def h2(codigo, m):
    k = codigo_a_entero(codigo)
    return 1 + (k % (m - 1))