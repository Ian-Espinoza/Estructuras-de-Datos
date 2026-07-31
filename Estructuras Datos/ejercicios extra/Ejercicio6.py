num1=int(input("Ingrese el primer número: "))
num2=int(input("Ingrese el segundo número: "))
num3=int(input("Ingrese el tercer número: "))

if num1 > num2 and num1 > num3:
    print("El ", num1, "es el mayor.")
elif num2 > num1 and num2 > num3:
    print("El ", num2, "es el mayor.")
else:
    print("El ", num3, "es el mayor.")