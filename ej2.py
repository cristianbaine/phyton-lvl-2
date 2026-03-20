import random
caracteres = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
longitud = int(input("que tan larga necesita su contraseña"))
clave = ""
for i in range(longitud):
    caracter = random.choice(caracteres)
    clave += caracter
print(clave)