def conteo_de_materias(materia1: str, materia2: str, materia3: str) -> int:
    
    favoritas = ["programacion", "matematica", "filosofia", "literatura"]
    
    
    materias = [materia1, materia2, materia3]
    
    
    contador = 0
    
    for materia in materias:
        for favorita in favoritas:
            if favorita in materia:  
                contador += 1
                break  
    
    return contador