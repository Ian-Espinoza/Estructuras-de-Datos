def contar_vocales(frase):
    vocales = "aeiouAEIOU"
    contador = 0
    for letra in frase:
        if letra in "aeiou":
            contador += 1
    return contador

frase = input("Ingrese una frase: ")
vocales = contar_vocales(frase)
print("La frase tiene", vocales, "vocales")
