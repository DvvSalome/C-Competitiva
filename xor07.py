palabra = "label"
palabraFinal = []
for caracteres in palabra:
    ordenado = ord(caracteres)
    ordenado = ordenado ^ 13
    ordenado = chr(ordenado)
    palabraFinal.append(ordenado)

mensaje = "".join(palabraFinal)
print(mensaje)

