def ParesEntre(num1, num2):
    if num1 > num2:
        num1, num2 = num2, num1 
    for i in range(num1, num2 + 1):
        if i % 2 == 0:
            print(i)

par1 = int(input("Ingrese el primer número: "))
par2 = int(input("Ingrese el segundo número: "))
ParesEntre(par1, par2)