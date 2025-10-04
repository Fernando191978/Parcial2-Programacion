class Pila:
    def __init__(self):#inicializa la pila como una lista vacía
        self.elementos = []

    def apilar(self, elemento):#agrega un elemento a la cima de la pila
        self.elementos.append(elemento)

    def desapilar(self):#elimina y devuelve el elemento de la cima de la pila
        if not self.esta_vacia():#verifica si la pila no está vacía
            return self.elementos.pop()
        return None

    def esta_vacia(self):#verifica si la pila está vacía
        return len(self.elementos) == 0

    def ver_cima(self):#devuelve el elemento de la cima de la pila sin eliminarlo
        if not self.esta_vacia():#verifica si la pila no está vacía
            return self.elementos[-1]
        return None
def invertir_lista(lista):#invierte el orden de los elementos en una lista usando una pila
    pila = Pila()#crear una instancia de la clase Pila
    for elemento in lista:#agregar elementos a la pila
        pila.apilar(elemento)#agrega un elemento a la cima de la pila
    lista_invertida = []#crear una lista para almacenar los elementos invertidos
    while not pila.esta_vacia():#mientras la pila no esté vacía
        lista_invertida.append(pila.desapilar())#elimina y agrega el elemento de la cima de la pila a la lista
    return lista_invertida#devuelve la lista invertida

# Ejemplo de uso
if __name__ == "__main__":
    lista_original = [1, 2, 3, 4, 5]
    lista_invertida = invertir_lista(lista_original)
    print("Lista original:", lista_original)
    print("Lista invertida:", lista_invertida)