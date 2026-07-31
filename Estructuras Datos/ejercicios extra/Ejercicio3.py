def areaRec(base, altura): return base * altura

base = float(input("Ingrese la base del rectángulo: "))
altura = float(input("Ingrese la altura del rectángulo: "))
print("El área del rectángulo es:", areaRec(base, altura))
print("El perimetro del rectángulo es:", 2 * (base + altura))