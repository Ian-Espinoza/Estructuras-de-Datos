def es_palindromo(palabra):
    palabra = palabra.lower()  # Convertir a minúsculas para ignorar mayúsculas
    return palabra == palabra[::-1]  # Comparar la palabra con su reverso
palabra = input("Ingrese una palabra: ")
if es_palindromo(palabra):
    print("La palabra es un palíndromo.")
else:
    print("La palabra no es un palíndromo.")