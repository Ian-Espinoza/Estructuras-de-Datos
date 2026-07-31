def ifNegativo(numero):
    if numero < 0:
        return "El número es negativo."
    else:
        return "El número es positivo."

numero = int(input("Ingrese un número: "))
print(ifNegativo(numero))