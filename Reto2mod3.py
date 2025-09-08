def mismos_digitos(a: int, b: int) -> bool:
    digitos_a = set(str(a))
    digitos_b = set(str(b))
    return digitos_a == digitos_b
print(mismos_digitos(998, 89))     
print(mismos_digitos(123, 321))    
print(mismos_digitos(123, 3214))  