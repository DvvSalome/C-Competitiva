


numeroA = 66528
numeroB = 52920

while numeroB > 0:  # Cambiamos la condición
    resultado = numeroA % numeroB
    numeroA = numeroB  # Rotar
    numeroB = resultado  # Rotar
    
print(numeroA)