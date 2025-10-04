class Cola:
    def __init__(self):
        self.items = []#inicializa la cola como una lista vacía

    def encolar(self, item):
        self.items.append(item)#agrega un elemento al final de la cola

    def desencolar(self):
        if not self.esta_vacia():#verifica si la cola no está vacía
            return self.items.pop(0)#elimina y devuelve el primer elemento de la cola
        return None

    def frente(self):
        if not self.esta_vacia():#verifica si la cola no está vacía
            return self.items[0]#devuelve el primer elemento de la cola sin eliminarlo
        return None

    def esta_vacia(self):
        return len(self.items) == 0#verifica si la cola está vacía
    
    def tamano(self):
        return len(self.items)#devuelve el número de elementos en la cola

    def __str__(self):
        return str(self.items)#devuelve una representación en cadena de la cola




#Ejemplo de uso: gira los elementos de una lista k posiciones a la derecha
def rotar_lista_k_posiciones(lista, k):
    cola = Cola()#crear una instancia de la clase Cola
    for elemento in lista:#agregar elementos a la cola
        cola.encolar(elemento)#agrega un elemento al final de la cola
    
    for _ in range(k):#realizar k rotaciones
        elemento = cola.desencolar()#elimina y devuelve el primer elemento de la cola
        if elemento is not None:#verifica si el elemento no es None
            cola.encolar(elemento)#agrega el elemento al final de la cola
    
    lista_rotada = []#crear una lista para almacenar los elementos rotados
    while not cola.esta_vacia():#mientras la cola no esté vacía
        lista_rotada.append(cola.desencolar())#elimina y agrega el primer elemento de la cola a la lista

    return lista_rotada#devuelve la lista rotada
# Ejemplo de uso
if __name__ == "__main__":
    lista = [1, 2, 3, 4, 5]
    k = 2
    print("Lista original:", lista)
    lista_rotada = rotar_lista_k_posiciones(lista, k)
    print("Lista rotada:", lista_rotada)