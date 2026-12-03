import heapq
from collections import Counter

tabla = Counter(b'Hola')          # crea una tabla con formato de diccionario --> {simbolo: nº veces que se repite}

pila = [(frec, simbolo, simbolo) for simbolo, frec in tabla.items()] # convierte la tabla a una pila, que guarda primero los valores mas pequeños
heapq.heapify(pila)
indice = 256                    # los simbolos usan 0-255, los nodos internos 256 en adelante

while len(pila) > 1:                                                # se recorre los elementos de la pila, hasta que en esta solo quede uno o menos
    f1, _, nodo1 = heapq.heappop(pila)                              # se extraen dos elementos con la informacion de su frecuencia de aparicion y el simbolo que representa
    f2, _, nodo2 = heapq.heappop(pila)                              # se devuelve a la fila ambos elementos , creando una rama superior resultado de unir las ramas inferiores
    heapq.heappush(pila, (f1 + f2, indice, (nodo1, nodo2)))         #
    indice += 1                                                     # cada indice es unico y se usa para evitar que se produzcan errores al intentar comparar el tercer elemento

print(pila)
pila = pila[0][2] # limpiar los valores de frecuancia y indice que solo se usan para crear el arbol
print(pila) 
