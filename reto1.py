genero = int(input("Ingrese su género. (1 Femenino, 2 Masculino) "))
hemoglobina = float(input("Cuál es el valor de su hemoglobina? "))
if genero == 1:
        if hemoglobina < 12.6:
            print ("Baja") 
        elif 12.2 <= hemoglobina <= 15:
            print ("Normal")
        else:
            print ("Alta")
    
elif genero == 2:  
        if hemoglobina < 12.2:
            print ("Baja")
        elif 12.6 <= hemoglobina <= 16.6:
            print ("Normal")
        else:
            print ("Alta")
else:
 print ("No es posible generar la alerta")