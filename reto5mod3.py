def buscar_elemento(entrada: list, buscado: int) -> int:
    for i in range(len(entrada)):
        if entrada[i] == buscado:
            return i
    return -1