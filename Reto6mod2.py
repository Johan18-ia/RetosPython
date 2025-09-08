def mejor_del_salon(est1, est2, est3, est4, est5):
    estudiantes = [est1, est2, est3, est4, est5]
    
    mejor_nombre = None
    mejor_promedio = -1
    
    for est in estudiantes:
        promedio = (est["matematicas"] + est["español"] + est["ciencias"] +
                    est["literatura"] + est["arte"]) / 5
        
        if (promedio > mejor_promedio or 
            (promedio == mejor_promedio and est["nombre"].lower() < mejor_nombre.lower())):
            mejor_promedio = promedio
            mejor_nombre = est["nombre"]
    
    return mejor_nombre