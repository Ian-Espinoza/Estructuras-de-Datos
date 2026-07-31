def elevado(n):
    if n < 0:
        print("El número debe ser mayor o igual a cero.")
    else:
        resultado = n ** n
        print(f"El número {n} elevado a la potencia {n} es: {resultado}")
        return resultado

num = int(input("Ingrese un número entero positivo para calcular su potencia: "))
elevado(num)