def escribir_en_archivo(nombre_archivo, palabras):
    with open(nombre_archivo, "w") as f:
        for palabra in palabras:
            f.write(palabra + "\n")

nombre_archivo = input("Ingrese el nombre del archivo: ")
palabras = []
while True:
    palabra = input("Ingrese una palabra (o 'salir' para terminar): ")
    if palabra.lower() == 'salir':
        break
    palabras.append(palabra)
