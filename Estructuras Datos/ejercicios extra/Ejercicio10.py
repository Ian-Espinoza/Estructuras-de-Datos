def sumaNums(n):
    if n < 0:
        return "El número debe ser mayor o igual a cero."
    else:
        suma = 0
        for i in range(n + 1):
            suma += i
        return suma

num = int(input("Ingrese un número entero positivo para calcular la suma: "))
resultado = sumaNums(num)
print("La suma de los números del 0 al", num, "es:", resultado)