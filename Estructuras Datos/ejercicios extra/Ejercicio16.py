
def invertir_cadena(cadena):
    return cadena[::-1]

palabra=str(input("Ingrese una cadena de texto: "))
print("La cadena invertida es: ", end="")
print(invertir_cadena(palabra))