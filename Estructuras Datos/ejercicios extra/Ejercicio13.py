import random
def cantDado(num):
    for i in range(num):
        print(random.randint(1, 6))
    
num = int(input("Ingrese la cantidad de veces que desea lanzar el dado: "))
suma = cantDado(num)