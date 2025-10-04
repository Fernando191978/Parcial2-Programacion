class Pila:
    def __init__(self):
        self.items = []#inicializa la pila como una lista vacía

    def apilar(self, item):#agrega un elemento a la cima de la pila
        self.items.append(item)

    def desapilar(self):#elimina y devuelve el elemento de la cima de la pila
        if not self.esta_vacia():#verifica si la pila no está vacía
            return self.items.pop()
        return None

    def ver_cima(self):#devuelve el elemento de la cima de la pila sin eliminarlo
        if not self.esta_vacia():#verifica si la pila no está vacía
            return self.items[-1]
        return None

    def esta_vacia(self):#verifica si la pila está vacía
        return len(self.items) == 0
    
    def tamano(self):#devuelve el número de elementos en la pila
        return len(self.items)
    
    def __str__(self):
        return str(self.items)

