def calcular_definitivas(estudiantes: list) -> list:
    resultado = []
    
    for est in estudiantes:
        nombre = est["nombre"]
        nota = est["nota"]
        if nota >= 4.5:
            nota_aprox = 5.0
        elif nota >= 3.5:
            nota_aprox = 4.0
        elif nota >= 2.5:
            nota_aprox = 3.0
        else:
            nota_aprox = 1.5
        resultado.append({"nombre": nombre, "nota": nota_aprox})
    
    return resultado