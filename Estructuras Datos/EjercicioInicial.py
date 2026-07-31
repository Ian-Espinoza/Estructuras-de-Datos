print("hello world")

def areaCuadrado(lado):
  return lado**2
lado=float(input("Digite el valor del lado: "))
areaCuadrado(lado)

def perimetroCuadrado(lado):
  print(lado*4)
lado=float(input("Digite el valor del lado: "))
perimetroCuadrado(lado)
import math

def areaCirculo(radio):
  print(math.pi*radio**2)
radio=float(input("Digite el valor del radio: "))
areaCirculo(radio)

def perimetroCirculo(radio):
  print(2*math.pi*radio)
radio=float(input("Digite el valor del radio: "))
perimetroCirculo(radio)

def areaTriangulo(base,altura):
  print((base*altura)/2)
base=float(input("Digite el valor de la base: "))
altura=float(input("Digite el valor de la altura: "))
areaTriangulo(base,altura)

def perimetroTriangulo(lado1,lado2,lado3): 
  print(lado1+lado2+lado3)
lado1=float(input("Digite el valor del lado 1: "))
lado2=float(input("Digite el valor del lado 2: "))
lado3=float(input("Digite el valor del lado 3: "))
perimetroTriangulo(lado1,lado2,lado3)