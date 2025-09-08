def picas_y_fijas(numero_secreto: int, intento: int) -> dict:
    secreto_str = str(numero_secreto)
    intento_str = str(intento)

    fijas = 0
    picas = 0

    for i in range(len(secreto_str)):
        if secreto_str[i] == intento_str[i]:
            fijas += 1
        elif intento_str[i] in secreto_str:
            picas += 1

    return {"PICAS": picas, "FIJAS": fijas}

print(picas_y_fijas(1234, 1325))  