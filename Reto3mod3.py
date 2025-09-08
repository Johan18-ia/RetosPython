def contar_caracteres_repetidos(cadena: str) -> int:
    contador = {}
    for c in cadena:
        contador[c] = contador.get(c, 0) + 1
    
    repetidos = sum(1 for v in contador.values() if v > 1)
    
    return repetidos
print(contar_caracteres_repetidos("banana"))  
print(contar_caracteres_repetidos("hola"))    
print(contar_caracteres_repetidos("mississippi")) 