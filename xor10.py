numeroA = 15
numeroB = 10

resultado = numeroA % numeroB 

while resultado > 0:
   nuevoResultado = numeroB % resultado
   numeroA = numeroB
   numeroB = resultado
   
print(numeroA)