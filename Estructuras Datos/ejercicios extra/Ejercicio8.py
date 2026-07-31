def cuentaRegresiva(n):
    if n <= 0:
        print("El número debe ser mayor o igual a cero.")
    else:
        for i in range(n, 0, -1):
            print(i)

num=int(input("Ingrese un número entero positivo para la cuenta regresiva: "))
cuentaRegresiva(num)