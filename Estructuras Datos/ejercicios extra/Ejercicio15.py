import random
import string

def generar_contraseña(L):
    caracteres = string.ascii_letters + string.digits
    contraseña = ''.join(random.choice(caracteres) for _ in range(L))
    return contraseña

L = int(input("Ingresa la longitud de la contraseña: "))
print("Contraseña generada:", generar_contraseña(L))