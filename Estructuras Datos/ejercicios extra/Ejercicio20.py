def analizar_archivo(ruta_archivo):
    try:
        with open(ruta_archivo, 'r') as archivo:
            contenido = archivo.read()
            lineas = contenido.splitlines()
            palabras = contenido.split()
            caracteres = len(contenido)

            print(f"Número de líneas: {len(lineas)}")
            print(f"Número de palabras: {len(palabras)}")
            print(f"Número de caracteres: {caracteres}")

    except FileNotFoundError:
        print("El archivo no se encontró. Por favor, verifica la ruta.")
    except Exception as e:
        print(f"Ocurrió un error: {e}")