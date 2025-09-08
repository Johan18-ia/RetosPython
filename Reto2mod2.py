def clasificar_regalo(id: int) -> str:
    id_str = str(id)
    es_palindromo = (id_str == id_str[::-1])
    es_par = (id % 2 == 0)
    
    if es_palindromo and not es_par:  
        return "girl"
    elif es_palindromo and es_par:    
        return "boy"
    elif es_par and not es_palindromo: 
        return "man"
    else:                              
        return "woman"