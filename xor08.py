key1 = " a6c8b6733c9b22de7bc0253266a3867df55acde8635e19c73313"

key21 = "37dcb292030faa90d07eec17e3b1c6d8daf94c35d4c9191a5e1e"


key23 = "c1545756687e7573db23aa1c3452a098b71a7fbf0fddddde5fc1"
flag = " 04ee9855208a2cd59091d04767ae47963170d1660df7f56f5faf"
k1 = bytes.fromhex(key1)
k21 = bytes.fromhex(key21)
k23 = bytes.fromhex(key23)
fl = bytes.fromhex(flag)


#separar los enteros byte a byte en un array de las 3 llaves

llave1 = [];
for enteros in k1:
    llave1.append(enteros)

llave21 = []
for enteros in k21:
    llave21.append(enteros)

llave23 = []
for enteros in k23:
    llave23.append(enteros)

bandera_pista = []
for enteros in fl:
    bandera_pista.append(enteros)



#Encontrar la llave 2  xorEando la pista por la key que ya tenemos
llave2 = []
for a,b in zip(llave1, llave21):
    llave2.append(a ^ b)

# la llave 3 es igual a pista de ( llave 3 xor llave 2 ) xor la llave que ya tenemos, la 2 
llave3 = []
for a,b in zip(llave2, llave23):
    llave3.append(a ^ b)


flag_final = []

# se XORea, la bandera final es igual a la pista xor las demas llaves
for a, b, c, d in zip(llave1, llave2, llave3, bandera_pista):
    flag_final.append(a ^ b ^ c ^ d)



flag_bytes = bytes(flag_final)  
print(flag_bytes.decode())       






