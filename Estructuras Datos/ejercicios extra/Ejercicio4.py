def ParoImpar(numero):
    if numero % 2 == 0:
        return "El número es par."
    else:
        return "El número es impar."

numero = int(input("Ingrese un número: "))
print(ParoImpar(numero))