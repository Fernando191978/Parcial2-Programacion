def contar_pares(lista):
    contador = 0             # O(1) - asignación constante
    for numero in lista:     # O(n) - iteración sobre la lista
        if numero % 2 == 0:  # O(1) - operación modulo constante
            contador += 1    # O(1) - incremento constante
    return contador          # O(1) - retorno constante

"""Operaciones constantes: 3 (inicialización, condición, retorno)

Operaciones en el bucle: 2 por elemento (condición + posible incremento)

Total: 3 + 2n operaciones

En notación Big O: O(3 + 2n) = O(n)"""