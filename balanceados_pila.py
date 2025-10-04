class Pila:
    def __init__(self):#inicializa la pila como una lista vacía
        self.items = []
    
    def esta_vacia(self):#verifica si la pila está vacía
        return len(self.items) == 0
    
    def apilar(self, item):#agrega un elemento a la cima de la pila
        self.items.append(item)

    def desapilar(self):#elimina y devuelve el elemento de la cima de la pila
        if not self.esta_vacia():
            return self.items.pop()
        return None

    def ver_cima(self):#devuelve el elemento de la cima de la pila sin eliminarlo
        if not self.esta_vacia():
            return self.items[-1]
        return None

def verificar_balanceado(expresion):#Verifica si los paréntesis, corchetes y llaves en una expresión están balanceados
    pila = Pila()#crear una instancia de la clase Pila
    pares = {')': '(', ']': '[', '}': '{'}# Diccionario para pares de símbolos
    
    for caracter in expresion:
        if caracter in '([{':# Es un símbolo de apertura - lo apilamos
            pila.apilar(caracter)
        elif caracter in ')]}': # Es un símbolo de cierre
            if pila.esta_vacia():# Hay un cierre sin apertura - INVÁLIDO
                return "Inválido"

            tope = pila.desapilar()
            if tope != pares[caracter]: # Verificamos si el último símbolo abierto coincide
                return "Inválido" # No coincide - INVÁLIDO
    # Al final, la pila debe estar vacía (todos los símbolos cerrados)
    if pila.esta_vacia():
        return "Válido"
    else:
        return "Inválido"


def probar_balanceado():
    ejemplos = [
        "{[()]}",      # Válido
        "{[(])}",      # Inválido
        "(){}[]",      # Válido
        "({[}])",      # Inválido
        "((()))",      # Válido
        "((())",       # Inválido - falta cerrar
        ")))(((",      # Inválido - cierres sin apertura
        "",            # Válido (vacío)
        "solo texto",  # Válido (sin símbolos)
        "(a + b * {c - d})",  # Válido
    ]
    
    for expr in ejemplos:
        resultado = verificar_balanceado(expr)
        print(f"'{expr}' → {resultado}")

# Ejecutar pruebas
if __name__ == "__main__":
    probar_balanceado()