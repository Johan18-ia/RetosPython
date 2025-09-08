def sucesion_fibonacci(cantidad_numeros: int) -> str:
    if cantidad_numeros <= 0:
        return ""
    fib = [0, 1]
    
    for i in range(2, cantidad_numeros):
        fib.append(fib[-1] + fib[-2])
    fib = fib[:cantidad_numeros]

    return ",".join(map(str, fib))

print(sucesion_fibonacci(18))
