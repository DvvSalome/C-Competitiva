# 1. Mensaje en hex
flag = "0e0b213f26041e480b26217f27342e175d0e070a3c5b103e2526217f27342e175d0e077e263451150104"


# 2. Convertir a bytes
flagBytes = bytes.fromhex(flag)

# 3. Probar cada posible byte secreto
for secreto in range(256):
    # XOR de todos los bytes con el secreto
    mensaje = bytearray()
    for b in flagBytes:
        mensaje.append(b ^ secreto)
    try:
        # Intentar convertir a texto
        print(secreto, mensaje.decode())
    except:
        # Ignorar errores de decodificación
        continue
