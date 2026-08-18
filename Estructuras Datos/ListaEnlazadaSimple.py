class Nodo:
    def __init__(self,contenido):
        self.data=contenido
        self.next=None

class ListaSimplementeEnlazada:
    def __init__(self):
        self.head=None

    def insertarAlFinal(self,contenido):
        nuevoNodo=Nodo(contenido)
        if self.head==None:
            self.head=nuevoNodo
        else:
            actual=self.head
            while actual.next is not None:
                actual=actual.next
            actual.next=nuevoNodo

    def insertarAlInicio(self,contenido):
        nuevoNodo=Nodo(contenido)
        if self.head==None:
            self.head=nuevoNodo
        else:
            nuevoNodo.next=self.head
            self.head=nuevoNodo

    def insertarAlMedio(self,contenido):
        nuevoNodo=Nodo(contenido)
        if self.head==None:
            self.head=nuevoNodo
        else:
            actual=self.head
            contador=0
            while actual is not None:
                contador+=1
                actual=actual.next
            posicion=contador//2
            actual=self.head
            for i in range(posicion-1):
                actual=actual.next
            nuevoNodo.next=actual.next
            actual.next=nuevoNodo

    def insertarEnPosicion(self,contenido,posicion):
        nuevoNodo=Nodo(contenido)
        if posicion==0:
            self.insertarAlInicio(contenido)
        else:
            actual=self.head
            for i in range(posicion-1):
                if actual is None:
                    print("Posición fuera de rango")
                    return
                actual=actual.next
            if actual is None:
                print("Posición fuera de rango")
                return
            nuevoNodo.next=actual.next
            actual.next=nuevoNodo

    def display(self):
        actual=self.head
        while actual is not None:
            print(actual.data,end="->")
            actual=actual.next
        print("None")

    def displayRecursivo(self, nodo):
        if nodo is None:
            print("None")
            return
        print(nodo.data, end="->")
        self.displayRecursivo(nodo.next)

    def eliminarEnPosicion(self, posicion):
        if self.head is None:
            print("La lista está vacía.")
            return
        if posicion == 0:
            self.head = self.head.next
            return
        actual = self.head
        contador = 0
        while actual.next is not None and contador < posicion - 1:
            actual = actual.next
            contador += 1
        if actual.next is None:
            print("Posición fuera de rango.")
            return
        actual.next = actual.next.next

    def eliminarAlInicio(self):
        if self.head is None:
            print("lista  vacía.")
            return
        self.head = self.head.next

    def listaVacia(self):
        if self.head is None:
            print("La lista está vacía.")
        else:
            print("La lista no está vacía.")

    def buscarElemento(self,elemento):
        actual=self.head
        while actual is not None:
            if actual.data==elemento:
                print("Elemento encontrado")
                return
            actual=actual.next
        print("Elemento no encontrado")
        return 

    def menu(self):
        while True:
            print("\nMenú:")
            print("1. Insertar al final")
            print("2. Insertar al inicio")
            print("3. Insertar al medio")
            print("4. Insertar en posición")
            print("5. Eliminar en posición")
            print("6. Eliminar al inicio")
            print("7. Mostrar lista")
            print("8. Buscar elemento")
            print("9. Verificar si la lista está vacía")
            print("10. Salir")
            opcion=int(input("\nDigite una opción del menú: "))
            if opcion==1:
                contenido=int(input("Digite el contenido: "))
                self.insertarAlFinal(contenido)
            elif opcion==2:
                contenido=int(input("Digite el contenido: "))
                self.insertarAlInicio(contenido)
            elif opcion==3:
                contenido=int(input("Digite el contenido: "))
                self.insertarAlMedio(contenido)
            elif opcion==4:
                contenido=int(input("Digite el contenido: "))
                posicion=int(input("Digite la posición: "))
                self.insertarEnPosicion(contenido,posicion)
            elif opcion==5:
                posicion=int(input("Digite la posición: "))
                self.eliminarEnPosicion(posicion)
            elif opcion==6:
                self.eliminarAlInicio()
            elif opcion==7:
                self.display()
            elif opcion==8:
                elemento=int(input("Digite el elemento a buscar: "))
                self.buscarElemento(elemento)
            elif opcion==9:
                self.listaVacia()
            elif opcion==10:
                break

print("Lista enlazada simple creada")
Lista1=ListaSimplementeEnlazada()

print("\nAñadiendo elementos a la lista")
Lista1.insertarAlFinal(1)
Lista1.insertarAlFinal(2)
Lista1.insertarAlFinal(3)
Lista1.insertarAlFinal(4)
Lista1.insertarAlFinal(5)
Lista1.insertarAlFinal(6)
Lista1.display()
Lista1.displayRecursivo(Lista1.head)

Lista1.menu()